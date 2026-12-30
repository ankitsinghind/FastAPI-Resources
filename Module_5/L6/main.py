# Rate Limiting - It is a technique that controls incoming and outgoing traffic to or from network.

# Avoids Server Crash

# pip install slowapi

from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
from slowapi import Limiter
from slowapi.util import get_remote_address
from slowapi.errors import RateLimitExceeded

app = FastAPI()

# Limiter Setup

limiter = Limiter(key_func=get_remote_address)
app.state.limiter = limiter


# Error Handle
@app.exception_handler(RateLimitExceeded)
def rate_limt_handler(request : Request, exc : RateLimitExceeded):
    return JSONResponse(
        status_code=429,
        content={
            "message" : "Rate Limit Exceded. Please try later again"
        }
    )

# Rate Limiter API
@app.get("/data")
@limiter.limit("5/minute") # Limit to 5 requests per minute
def get_data(request : Request):
    return{
        "message" : "Success"
    }