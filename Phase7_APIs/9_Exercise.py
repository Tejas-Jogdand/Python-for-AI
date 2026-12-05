# Exercise 1 — Fetch API data
# Write a Python program that:
# 1. Sends a GET request to https://jsonplaceholder.typicode.com/posts/1.
# 2. Checks the response status.
# 3. Handles request errors.
# 4. Extracts and prints the title and body.
# Requirements: Use requests, try-except, raise_for_status() and timeout.

# import httpx
import requests

try:

    url = "https://jsonplaceholder.typicode.com/posts/1"

    # response = httpx.get(url,timeout=10)
    response = requests.get(url,timeout=10)
    response.raise_for_status()

    print(response.status_code)
    data = response.json()
    print(data['title'])
    print(data['body'])

# except httpx.RequestError as error:
except requests.RequestException as error:
    print(error)