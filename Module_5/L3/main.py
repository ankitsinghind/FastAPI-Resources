# Web Crawling

# pip install beautifulsoup4

# import requests
# from bs4 import BeautifulSoup

# url = "https://www.examaple.com"

# response = requests.get(url)

# soup = BeautifulSoup(response.text, "html.parser")

# print(soup.title.text)

from fastapi import FastAPI
import requests
from bs4 import BeautifulSoup

app = FastAPI()

@app.get("/news")
def get_news():

    url = 'https://indianexpress.com/'

    response = requests.get(url)

    soup = BeautifulSoup(response.text, "html.parser")

    news_title = []

    for item in soup.find_all("a", class_="article-click"):
        news_title.append(item.text)
    return {"news" : news_title}
        