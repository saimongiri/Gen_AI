import requests

# Chuck Norris API 
url = "https://api.chucknorris.io/jokes/random"

# Https request to get JSON response
response = requests.get(url)

# Converting JSON Into Dictionary form
data = response.json()

# Displaying individual information of response from dictionary
print("Joke id : ", data["id"])
print("Joke : ", data["value"])
print("URL : ", data["url"])
print("Icon : ",data["icon_url"])