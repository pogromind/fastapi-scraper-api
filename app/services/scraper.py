from typing import Dict, Any
import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin
from .ai_generator import extract_structured_data_with_openai

def scrape_url(url: str) -> Dict[str, Any]:
    response = requests.get(url)
    response.raise_for_status()

    soup = BeautifulSoup(response.text, 'html.parser')

    title = soup.title.string.strip() if soup.title and soup.title.string else ''
    images = []
    for img in soup.find_all('img'):
        # Prefer src, but also handle srcset (may contain multiple URLs)
        if img.get('src'):
            images.append(urljoin(url, img['src']))
        elif img.get('srcset'):
            # srcset can have multiple URLs, take the first one
            srcset_urls = [s.split()[0] for s in img['srcset'].split(',')]
            if srcset_urls:
                images.append(urljoin(url, srcset_urls[0]))
   
    short_description = ''
    meta_desc = soup.find('meta', attrs={'name': 'description'})
    if meta_desc and meta_desc.get('content'):
        short_description = meta_desc['content']
    full_text = ' '.join(p.get_text(separator=' ', strip=True) for p in soup.find_all('p'))

    raw_content = {
        "title": title,
        "short_description": short_description,
        "full_text": full_text
    }

    structured_data = extract_structured_data_with_openai(raw_content)

    scraped_data = {
        'title': structured_data.get('title', title),
        'images': images,
        'short_description': structured_data.get('short_description', short_description),
        'full_text': structured_data.get('full_text', full_text),
        'extra_data': structured_data.get('extra_data', {})
    }
    return scraped_data