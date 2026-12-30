# Third Party API Integration

# https://jsonplaceholder.typicode.com/

# pip install requests

# import requests

# response = requests.get("https://jsonplaceholder.typicode.com/posts")

# data = response.json()
# print(data)

from fastapi import FastAPI, HTTPException
import requests

app = FastAPI()

# Get All Data
@app.get("/posts")
def get_posts():
    response = requests.get('https://jsonplaceholder.typicode.com/posts')
    return response.json()
# Get Single Data
@app.get("/posts/{userId}")
def get_post(userId : int):
    response = requests.get(f'https://jsonplaceholder.typicode.com/posts/{userId}')

    if response.status_code != 200:
        raise HTTPException(status_code=response.status_code, detail = "userId not found")
    return response.json()