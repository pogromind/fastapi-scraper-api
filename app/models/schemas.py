from pydantic import BaseModel
from typing import Optional, List

class ScrapeRequest(BaseModel):
    url: str

class ScrapeResponse(BaseModel):
    title: str
    images: List[str]
    short_description: str
    full_text: str
    extra_data: Optional[dict]

class AIGenerationResponse(BaseModel):
    title: str
    intro: str
    body: str
    highlights: List[str]
    conclusion: str

class FullResponse(BaseModel):
    scraped_data: ScrapeResponse
    generated_post: AIGenerationResponse