"""
API for Air Pollution Statistics

This module defines a FastAPI application that provides endpoints to retrieve air pollution statistics.
The application includes caching to reduce database load and improve response times.

Endpoints:
  The two available endpoints retrieves average, median, and standard deviation of air pollution indicators.
  - /statistics/countries retrieves for each country across all years.
  - /statistics/years retrieves for each year across all countries.
  Continent data and income groups are excluded from results.

  Caching:
  - If the data is available in the cache, it is returned directly.
  - If not, data is fetched from the database and cached for subsequent requests.

  Error Handling:
  - Returns HTTP 204 (No Content) if no results are found.
  - Returns HTTP 422 (Unprocessable Entity) for other value-related errors.

Usage (for development purposes):
1. Initialize and run the FastAPI application by calling `start_api()`.
2. Access the endpoints via `http://127.0.0.1:8000/statistics/countries` and `http://127.0.0.1:8000/statistics/years`.

Note:
- The caching mechanism uses an in-memory TTL cache and is intended for development purposes. For production, consider a more robust caching solution like Redis.
- The air pollution data changes once per year, making possible a very long caching period and a cache refresh when new data is loaded.
"""

from fastapi import FastAPI, HTTPException
from src.database import AirPollutionDatabase
from src.models import CountriesStatistics, YearsStatistics
from cachetools import TTLCache

app = FastAPI()

# Define cache with a time-to-live (in seconds)
cache = TTLCache(maxsize=1000, ttl=60*60*24)

# Connect to data
db = AirPollutionDatabase()
db.connect()


@app.get("/statistics/countries", response_model=CountriesStatistics)
async def get_countries_statistics():
    """
    Retrieves average, median, and standard deviation of air pollution indicators for each country across all years.

    :return: The result as `CountriesStatistics`.

    :raises HTTPException: 204 if no results are found. 422 otherwise.
    """

    # Returns the cached result, if exists
    cache_key = f"statistics-countries"
    if cache_key in cache:
        return cache[cache_key]

    try:
        # Query statistics per country in database
        result = db.query_countries_statistics()
    except ValueError as ve:
        status_code = 204 if str(ve) == "No Results" else 422
        raise HTTPException(status_code=status_code, detail=str(ve))

    cache[cache_key] = result
    return result


@app.get("/statistics/years", response_model=YearsStatistics)
async def get_countries_statistics():
    """
    Retrieves average, median, and standard deviation of air pollution indicators for each year across all countries.

    :return: The result as `YearsStatistics`.

    :raises HTTPException: 204 if no results are found. 422 otherwise.
    """

    # Returns the cached result, if exists
    cache_key = f"statistics-years"
    if cache_key in cache:
        return cache[cache_key]

    try:
        # Query statistics per year in database
        result = db.query_years_statistics()
    except ValueError as ve:
        status_code = 204 if str(ve) == "No Results" else 422
        raise HTTPException(status_code=status_code, detail=str(ve))

    cache[cache_key] = result
    return result


def start_api():
    """
    Starts the FastAPI application using Uvicorn.
    The server listens on `127.0.0.1` and port `8000` with auto-reload enabled for development.
    """
    import uvicorn
    uvicorn.run("src.api:app", reload=True, host="127.0.0.1", port=8000)

