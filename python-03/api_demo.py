import requests

def fetch_random_cat_fact():
    url = "https://meowfacts.herokuapp.com/"

    try:
        response = requests.get(url)
        # Check if the request was successful
        response.raise_for_status()

        # Parse the JSON response
        data = response.json()
        # The fact is stored in a list under the key 'data'
        return data['data'][0]
        
    except requests.exceptions.RequestException as e:
        print(f"An error occurred: {e}")
        return None

def main():
    fact = fetch_random_cat_fact()
    if fact:
        print("Random Cat Fact:")
        print(fact)

if __name__ == "__main__":
    main()