import requests

url = "https://jsonplaceholder.typicode.com/posts/1"

try:
    response = requests.get(url, timeout=10)

    response.raise_for_status()

    data = response.json()

    print(data["title"])

except requests.exceptions.RequestException as error:
    print(f"API request failed: {error}")