import requests
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry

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
try:
    response = session.get(
        "https://api.chucknorris.io/jokes/random",
        timeout=5
    )
    response.raise_for_status()
    print(response.json())

except requests.RequestException as err:
    print("Request Failed :",err)