# Environment Variables
# pip installpython-dotenv

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
# import os
# from dotenv import load_dotenv
from config import Settings

app = FastAPI()

# load_dotenv()  # Load environment variables from .env file

# SECRET_KEY = os.getenv("SECRET_KEY")

# DB_URL = os.getenv("DB_URL")

# origin = os.getenv("ORIGIN")

origin = Settings.origin  # Access the origin from the Settings class


app.add_middleware(
    CORSMiddleware,
    allow_origins=origin, # type: ignore
    allow_credentials=True,
    allow_methods=["*"], # Allow all methods: GET, POST, PUT, DELETE
    allow_headers=["*"], # Allow all headers
)

@app.get("/")
def home():
    return {"message": "CORS is enabled API"}