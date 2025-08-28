from fastapi import APIRouter, HTTPException
from app.models.schemas import ScrapeRequest, FullResponse, ScrapeResponse, AIGenerationResponse
from app.services.scraper import scrape_url
from app.services.ai_generator import generate_post

router = APIRouter()

@router.post("/scrape", response_model=FullResponse)
async def scrape_endpoint(request: ScrapeRequest):
    try:
        scraped_data = scrape_url(request.url)
        generated_post = generate_post(scraped_data)
        return FullResponse(
            scraped_data=ScrapeResponse(**scraped_data),
            generated_post=AIGenerationResponse(**generated_post)
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))