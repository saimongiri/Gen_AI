from re import L
import requests
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry
from fastapi import FastAPI,HTTPException

app = FastAPI(
    title="Chuck Norris API",
    description="Chuck Norris API Jokes",
    version="1.0"
)

BASE_URL = "https://api.chucknorris.io/jokes"

# Configure retry Mechanism
retry_strategy = Retry(
    total=3, #Total no of retries after failure
    backoff_factor=1, # introduces increasing delays between attepts
    status_forcelist=[500,502,503,504], # what condition retry needs to attempt
    allowed_methods=["GET"]
)

# Create Session
session = requests.session()

# Attach retry configuration
adapter = HTTPAdapter(max_retries=retry_strategy)

session.mount("https://",adapter)
session.mount("http://",adapter)

# make api request
@app.get("/")
def home():
    return {"message":"Welcome to chuck norris API"}

@app.get("/random")
def get_random_jokes(category:str=None):
    try:
        response = session.get(
            f"{BASE_URL}/random",
            params= {"category":category} if category else {},
            timeout=10
        )
        response.raise_for_status
        return response.json()
    except session.exception.RequestException:
        raise HTTPException(
            status_code=502,
            detail="Unable to fetch jokes"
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
 