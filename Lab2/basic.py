import requests

# Getting API of chuck norris to get jokes in the form of json
url = "https://api.chucknorris.io/jokes/random"

# HTTP request to get json response
response = requests.get(url)

# print the output converting json into dictionary form
print(response.json())