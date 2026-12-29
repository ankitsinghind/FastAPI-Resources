# CORS Handling - Cross-Origin Resource Sharing (CORS) is a security feature implemented by web browsers to restrict web pages from making requests to a different domain than the one that served the web page. This is important for preventing malicious websites from accessing sensitive data on other domains

# When frontend and backend are hosted on different domains or ports, CORS issues can arise.

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

#Allowed Origin(Frontend URL)
origin = [
    "http://localhost:5173"
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origin,
    allow_credentials=True,
    allow_methods=["*"], # Allow all methods: GET, POST, PUT, DELETE
    allow_headers=["*"], # Allow all headers
)

@app.get("/")
def home():
    return {"message": "CORS is enabled API"}