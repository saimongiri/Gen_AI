import keyword
import requests

url = "https://api.chucknorris.io/jokes/search"

keyword = str(input("Enter a word : "))

response = requests.get(
    url,
    params={"query":keyword}
)

data = response.json()
print("Total Jokes : ",data["total"])

for joke in data["result"]:
    print(joke["value"])
    print("-"*50)