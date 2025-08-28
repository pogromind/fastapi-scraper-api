import os
from typing import Dict, Any, List
from openai import OpenAI
import json
import re
from dotenv import load_dotenv

load_dotenv()

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")

if not OPENAI_API_KEY:
    raise ValueError("OPENAI_API_KEY environment variable not set")

client = OpenAI(
  api_key=OPENAI_API_KEY,  # this is also the default, it can be omitted
)

def extract_structured_data_with_openai(raw_content: Dict[str, str]) -> Dict[str, Any]:
    functions = [
        {
            "name": "extract_structured_data",
            "description": "Extracts structured data from web page content.",
            "parameters": {
                "type": "object",
                "properties": {
                    "title": {"type": "string", "description": "The title of the page."},
                    "short_description": {"type": "string", "description": "A short description or summary."},
                    "full_text": {"type": "string", "description": "The main content of the page."},
                    "extra_data": {
                        "type": "object",
                        "properties": {
                            "author": {"type": "string"},
                            "publish_date": {"type": "string"},
                            "tags": {"type": "array", "items": {"type": "string"}},
                            "tables": {"type": "array", "items": {"type": "string"}}
                        },
                        "additionalProperties": True
                    }
                },
                "required": ["title", "short_description", "full_text"]
            }
        }
    ]

    prompt = (
        f"Extract the following fields from the web page content:\n"
        f"Title: {raw_content.get('title', '')}\n"
        f"Short Description: {raw_content.get('short_description', '')}\n"
        f"Full Text: {raw_content.get('full_text', '')}\n"
        f"Return as structured data."
    )

    response = client.chat.completions.create(
        model="gpt-4o",
        messages=[
            {"role": "system", "content": "You are a helpful assistant that extracts structured data from web pages."},
            {"role": "user", "content": prompt}
        ],
        functions=functions,
        function_call={"name": "extract_structured_data"}
    )

    # The function call arguments are in response.choices[0].message.function_call.arguments
    function_args = response.choices[0].message.function_call.arguments
    try:
        structured_data = json.loads(function_args)
    except Exception:
        structured_data = {}

    return structured_data

def generate_post(scraped_data: Dict[str, Any]) -> Dict[str, Any]:
    prompt = (
        f"Based on the following scraped data, generate a new post with the following sections:\n"
        f"Title, Intro, Body (rephrased/expanded), Highlights (key points as a list), Conclusion.\n\n"
        f"Scraped Data:\n"
        f"Title: {scraped_data.get('title', '')}\n"
        f"Short Description: {scraped_data.get('short_description', '')}\n"
        f"Full Text: {scraped_data.get('full_text', '')}\n"
        f"Extra Data: {scraped_data.get('extra_data', {})}\n"
        f"Format the highlights as a JSON array."
    )
    response = client.chat.completions.create(
        model="gpt-4o",
        messages=[
            {"role": "system", "content": "You are a helpful assistant that generates blog posts from structured data."},
            {"role": "user", "content": prompt}
        ]
    )
    content = response.choices[0].message.content

    def extract_section(name):
        match = re.search(rf"{name}:(.*?)(?=\n[A-Z][a-z]+:|\Z)", content, re.DOTALL)
        return match.group(1).strip() if match else ""

    title = extract_section("Title")
    intro = extract_section("Intro")
    body = extract_section("Body")
    highlights_raw = extract_section("Highlights")
    conclusion = extract_section("Conclusion")

    try:
        highlights = json.loads(highlights_raw)
        if not isinstance(highlights, list):
            highlights = [highlights_raw]
    except Exception:
        highlights = [highlights_raw] if highlights_raw else []

    return {
        "title": title,
        "intro": intro,
        "body": body,
        "highlights": highlights,
        "conclusion": conclusion
    }