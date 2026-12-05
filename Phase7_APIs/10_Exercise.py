# Exercise 2 — Send API data
# Write a program that sends a POST request to:

# https://jsonplaceholder.typicode.com/posts

# Send this payload:
# post = {    "title": "Learning Agentic AI",    "body": "Building agents using Python",    "userId": 1}

# Print the response status code and returned JSON.

import requests

try:
    url = "https://jsonplaceholder.typicode.com/posts"
    payload = {"title": "Learning Agentic AI",    "body": "Building agents using Python",    "userId": 1}

    response = requests.post(url,timeout=10,json=payload)

    response.raise_for_status()
    print(response.status_code)
    print(response.json())

except requests.RequestException as error :
    print(error)