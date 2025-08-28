from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.api.scrape import router as scrape_router

app = FastAPI(swagger_ui_parameters={"syntaxHighlight": {"theme": "obsidian"}})

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(scrape_router)

@app.get("/")
def read_root():
    return {"message": "Welcome to the FastAPI Scraper API"}