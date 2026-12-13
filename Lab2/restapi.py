from fastapi import FastAPI,HTTPException
from pydantic import HttpUrl
import requests


app = FastAPI(
    title="Chuck Norris Joke Service",
    description="A REST API for Chuck Norris jokes",
    version="1.0"
)

BASE_URL = "https://api.chucknorris.io/jokes"

@app.get("/")
def home():
    return {"message" : "Welcome to Chuck Norris API"}

@app.get("/joke")
def random_joke(category:str=None):
    try:
        response = requests.get(
            f"{BASE_URL}/random",
            params={"category":category} if category else {},
            timeout = 10
        )
        response.raise_for_status()
        return response.json()

    except requests.exceptions.RequestException:
        raise HTTPException(
            status_code=502,
            detail="External joke API unavailable"
        )

@app.get("/categories")
def categories():
    try:
        response = requests.get(
            f"{BASE_URL}/categories",
            timeout=10
        )
        response.raise_for_status()
        return response.json()
    
    except requests.exceptions.RequestException:
        raise HTTPException(
            status_code=502,
            detail="Unable to retrieve categories"
        )
    
@app.get("/search")
def search_jokes(query:str):
    try:
        response = requests.get(
            f"{BASE_URL}/search",
            params={"query":query},
            timeout=10
        )
        response.raise_for_status()
        return response.json()

    except requests.RequestException:
        raise HTTPException(
            status_code=502,
            detail="Unable to retrieve categories"
        )
    
