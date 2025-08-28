# FastAPI Scraper API

This project is a FastAPI application that provides an API service for scraping web pages and generating content using AI. The main endpoint is `/scrape`, which accepts a URL and returns scraped data along with AI-generated content.

## Project Structure

```
fastapi-scraper-api
├── app
│   ├── main.py               # Entry point for the FastAPI application
│   ├── api
│   │   └── scrape.py         # Defines the /scrape endpoint
│   ├── core
│   │   └── config.py         # Configuration settings for the application
│   ├── services
│   │   ├── scraper.py        # Scraping logic
│   │   └── ai_generator.py    # AI content generation logic
│   └── models
│       └── schemas.py        # Pydantic models for request and response
├── requirements.txt           # Project dependencies
└── README.md                  # Project documentation
```

## Installation

1. Clone the repository:
   ```
   git clone <repository-url>
   cd fastapi-scraper-api
   ```

2. Create a virtual environment:
   ```
   python -m venv venv
   ```

3. Activate the virtual environment:
   - On Windows:
     ```
     venv\Scripts\activate
     ```
   - On macOS/Linux:
     ```
     source venv/bin/activate
     ```

4. Install the required dependencies:
   ```
   pip install -r requirements.txt
   ```

## Usage

1. Start the FastAPI application:
   ```
   uvicorn app.main:app --reload
   ```

2. Access the API documentation at 
   `http://127.0.0.1:8000/docs`.
   `http://127.0.0.1:8000/redoc`
3. To use the `/scrape` endpoint, send a POST request with a JSON body containing the URL:
   ```json
   {
       "url": "https://example.com"
   }
   ```

## Acknowledgments

- FastAPI for the web framework
- BeautifulSoup4 or httpx for web scraping
- Pydantic for data validation
- OpenAI or HuggingFace for AI content generation