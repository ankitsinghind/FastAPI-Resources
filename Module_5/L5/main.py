# Caching - Storing frequently accessed data in a temporary storage location to performance

from fastapi import FastAPI
import requests
from bs4 import BeautifulSoup
import time

app = FastAPI()


# Storing Cache Data
cache_data = []
last_fetched = 0

@app.get("/news")
def get_news():
    global cache_data, last_fetched

    start_time = time.time()

    if time.time() - last_fetched > 60: # Cache for 60s
        print("Fetching new data...")

        url = 'https://news.ycombinator.com/'

        response = requests.get(url)

        soup = BeautifulSoup(response.text, "html.parser")

        cache_data = [
        item.get_text() for item in soup.find_all("span", class_="titleline")
        ]

        last_fetched = time.time()

    else:
        print("Using Cached data...")

    end_time = time.time()

    time_taken = round(end_time - start_time, 4)

    print("Time taken", time_taken)

    return{
        "Time taken" : time_taken,
        "data" : cache_data
    }
