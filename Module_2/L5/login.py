# Login Middleware - How much time API request takes to process
#Used in authentication, logging, performance monitoring and rate limiting.

from fastapi import FastAPI, Request
import time
app = FastAPI()

@app.middleware("http")
async def log_middleware(request: Request, call_next):
    start_time = time.time()

    response = await call_next(request)

    process_time = time.time() - start_time

    print(f"Path: {request.url.path} | Time: {process_time} seconds")

    return response

