# Pagination - Handling large ata easily by breaking it into small chunk page

from fastapi import FastAPI
import requests
from bs4 import BeautifulSoup

app = FastAPI()

@app.get("/news")
def get_news(page : int, limit: int = 5 ):

    url ='https://news.ycombinator.com/'

    response = requests.get(url)
    soup = BeautifulSoup(response.text, "html.parser")

    news = []

    for item in soup.find_all("span", class_="titleline"):
        news.append(item.text)


    # Pagination Logic

    start = (page - 1) * limit
    end = start + limit

    return{
        "page" : page,
        "limit" : limit,
        "total" : len(news),
        "data" : news[start : end]
    }
