import requests

# Chuck Norris API to get categorical jokes
url = "https://api.chucknorris.io/jokes/categories"

# Https request to the API to get response into the form of JSON
response = requests.get(url)

categories = response.json()

for category in categories:
    print(category)


interest = str(input("Enter your interest : "))

alt_url = "https://api.chucknorris.io/jokes/random"

for category in categories:
    if interest.lower()== category:
        responses = requests.get(
            alt_url,
            params={"category":interest}
        )
        data = responses.json()
        print(data["value"])
        break
