
import requests


class ChuckNorrisAPI:
    BASE_URL = "https://api.chucknorris.io/jokes"

    def __init__(self):
        self.session = requests.Session()

    def get_random_jokes(self, category=None):
        params = {}

        if category:
            params["category"] = category

        response = self.session.get(
            f"{self.BASE_URL}/random",
            params=params,
            timeout=10
        )

        response.raise_for_status()
        return response.json()

    def get_categories(self):
        response = self.session.get(
            f"{self.BASE_URL}/categories",
            timeout=10
        )

        response.raise_for_status()
        return response.json()

    def search_jokes(self, keyword):
        response = self.session.get(
            f"{self.BASE_URL}/search",
            params={"query": keyword},
            timeout=10
        )

        response.raise_for_status()
        return response.json()


api = ChuckNorrisAPI()

# Get random joke
joke = api.get_random_jokes()
print("Random joke:", joke["value"])

# Get categories
categories = api.get_categories()

print("\nAvailable categories:")
for category in categories:
    print(category)

# Search jokes
interested_keyword = input("\nEnter keyword for the joke: ")

result = api.search_jokes(interested_keyword)

print("\nTotal jokes found:", result["total"])

for joke in result["result"]:
    print(joke["value"])
