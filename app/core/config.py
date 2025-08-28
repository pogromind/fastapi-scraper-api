from pydantic import BaseSettings

class Settings(BaseSettings):
    AI_API_KEY: str
    AI_API_URL: str
    SCRAPER_USER_AGENT: str = "fastapi-scraper-api"

    class Config:
        env_file = ".env"

settings = Settings()