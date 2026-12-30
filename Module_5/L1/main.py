# API Test Pytest

# pip install pytest

from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def home():
    return {"message" : "Hello Shweta"}

@app.get("/add")
def add(a: int, b: int):
    return{"result" : a+b}