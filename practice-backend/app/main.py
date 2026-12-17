import math
import time
from fastapi import Request
from .services.application import create_app


app = create_app()

@app.get("/health")
def get_api():
    return {"message": "API is running!"}

@app.middleware("http")
async def request_time(request: Request, call_next):
    start_time = time.perf_counter()

    response = await call_next(request)

    duration = math.floor(time.perf_counter() - start_time)

    print(f"{request.url} -> {duration}s")

    return response
