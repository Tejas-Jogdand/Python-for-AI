import requests

url = "https://jsonplaceholder.typicode.com/posts"

payload = {
    "title": "Learning GenAI",
    "body": "Building AI applications with Python",
    "userId": 1
}

headers = {
    "Authorization": "Bearer YOUR_API_KEY",
    "Content-Type": "application/json"
}


response = requests.post(
    url,
    json=payload,            #automatically converts python object(dic in this case) to json 
    headers=headers,
    timeout=10
)

response.raise_for_status()

print(response.status_code)
print(response.json())