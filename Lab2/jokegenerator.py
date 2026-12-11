import requests
from urllib3 import response

BASE_URL = "https://api.chucknorris.io/jokes"


# Function to generate joke randomly or as categories 
def get_random_jokes(category=None):
    # created dict if category available then params need to store category
    params ={}
    if category:
        params["category"] = category
    
    try:
        response = requests.get(
            f"{BASE_URL}/random",
            params=params,
            timeout=10
        )

        response.raise_for_status()
        return response.json()["value"]
    
    except requests.exceptions.RequestException as Error:
        return f"API error : {Error}"
    

def get_categories():
    try:
        response = requests.get(
            f"{BASE_URL}/categories",
            timeout=10
        )
        response.raise_for_status()
        return response.json()
    
    except requests.exceptions.RequestException as error :
        return f"API Error : {error}"

while True:
    print("-"*50+"Chuck Norris Code Generator"+"-"*50)
    print(" 1. Random Jokes")
    print(" 2. Joke by Category")
    print(" 3. Show Categories")
    print(" 4. Exit")

    choice = int(input("Enter your choice : "))

    if choice == 1:
        print(get_random_jokes())
    elif choice == 2 :
        category = str(input("Enter your desire category : "))
        print(get_random_jokes(category))
    elif choice == 3:
        print(get_categories())
    elif choice == 4:
        break
    else :
        print("invalid choice")