# Smart AI Weather & Travel Advisory API

An async **FastAPI** + **LangGraph** + **Google Gemini** backend that fetches live weather data for any destination using Open-Meteo and generates personalized packing lists and travel safety advisories.

## Features

- **Async Weather Integration (`weather_service.py`):** Uses `httpx.AsyncClient` to geocode a city and fetch live temperature and windspeed from the Open-Meteo API.
- **LangGraph AI Workflow (`ai_advisor.py`):** Two-node `StateGraph` (`analyze_weather` → `generate_advisory`) combining deterministic weather categorization with Gemini structured output.
- **Lifespan & Dependency Injection (`app.py`, `deps.py`):** Compiles the LangGraph advisor once at startup via FastAPI `lifespan` and injects shared dependencies with `Depends()`.
- **Custom Exception Handling (`exceptions.py`):** Returns clean JSON error responses for `CityNotFoundError` (`404`) and `ExternalAPIError` (`503`).
- **Middleware:** `CORSMiddleware` and `X-Process-Time` latency header on every response.

## Tech Stack

- **Backend:** FastAPI, Pydantic v2, `httpx`
- **AI Orchestration:** LangGraph, LangChain, Google Gemini (`gemini-3.1-flash-lite`)
- **Testing:** `pytest` + `TestClient`

## Setup & Run

```bash
# 1. Create .env inside "Trip_advisory/"
GEMINI_API_KEY=your_api_key_here

# 2. Run the server (from repo root)
uvicorn Trip_advisory.app:app --reload
```

## Run Tests

```bash
pytest Trip_advisory/test_app.py -v
```
