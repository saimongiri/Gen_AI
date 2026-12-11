import requests

# Chuck Norris API
url = "https://api.chucknorris.io/jokes/random"


# Error Handling using Try catch and Except model
try: # If any error occurs it goes to except to raise flag
    response = requests.get(url,timeout=10)
    # Raise exception for unsuccessful HTTP status codes
    response.raise_for_status()

    data = response.json()

    print("Chunk Norris Says: ")
    print(data["value"])

# Show error when API doesnot provide response within time
except requests.exceptions.Timeout:
    print("Request timed out !")

# Gives error if Connection doesnot establish with API
except requests.exceptions.ConnectionError:
    print("Unable to connect to the API")

# Gives error when HTTP request gets error 
except requests.exceptions.HTTPError as error:
    print("HTTP error : ",error)

# Gives error when Request failed to procced
except requests.exceptions.RequestException as error:
    print("Request Exception : ", error)

except ValueError:
    print("Invalid JSON response")