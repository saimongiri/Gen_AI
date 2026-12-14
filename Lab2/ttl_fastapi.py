
from fastapi import FastAPI, HTTPException
import requests
from cachetools import TTLCache, cached
from threading import RLock

app = FastAPI(
    title="Chuck Norris Joke",
    description="Generate jokes using an external API",
    version="1.0"
)

BASE_URL = "https://api.chucknorris.io/jokes"

# Cache configuration
joke_cache = TTLCache(
    maxsize=100,
    ttl=60
)

cache_lock = RLock()


# Cached function for random jokes
@cached(
    cache=joke_cache,
    lock=cache_lock
)
def fetch_random_joke(category: str | None = None):
    try:
        upstream_response = requests.get(
            f"{BASE_URL}/random",
            params={"category": category} if category else {},
            timeout=10
        )

        upstream_response.raise_for_status()
        return upstream_response.json()

    except requests.RequestException as e:
        raise HTTPException(
            status_code=502,
            detail="Unable to fetch joke from external API"
        )


@app.get("/")
def home():
    return {
        "message": "Welcome to Chuck Norris API"
    }


@app.get("/random")
def get_random_joke(category: str | None = None):
    return fetch_random_joke(category)


@app.get("/categories")
def get_categories():
    try:
        upstream_response = requests.get(
            f"{BASE_URL}/categories",
            timeout=10
        )

        upstream_response.raise_for_status()
        return upstream_response.json()

    except requests.RequestException:
        raise HTTPException(
            status_code=502,
            detail="Unable to fetch joke categories"
        )


@app.get("/search")
def search_joke(query: str):
    try:
        upstream_response = requests.get(
            f"{BASE_URL}/search",
            params={"query": query},
            timeout=10
        )

        upstream_response.raise_for_status()
        return upstream_response.json()

    except requests.RequestException:
        raise HTTPException(
            status_code=502,
            detail="Unable to search jokes"
        )
