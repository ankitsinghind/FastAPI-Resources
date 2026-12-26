# Async Programming - Non-blocking code. Multiple REquest at a time

import time
import asyncio

# def get_data():
#     time.sleep(5)
#     return "Done"

async def task():
    await asyncio.sleep(5) #Wait without blocking

from fastapi import FastAPI

app = FastAPI()

@app.get("/")
async def home():
    await asyncio.sleep(5)
    return{"message" : "Async"}