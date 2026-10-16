import os

import redis
from fastapi import FastAPI

app = FastAPI(title="Ops Ready Platform")

REDIS_HOST = os.getenv("REDIS_HOST", "redis")
REDIS_PORT = int(os.getenv("REDIS_PORT", "6379"))

@app.get("/")
def home():
    return {
        "project": "ops-ready-platform",
        "message": "Multi-container application is running!"
    }

@app.get("/health")
def health():
    return {"status": "healthy"}

@app.get("/api/v1/visits")
def visits():
    client = redis.Redis(
        host=REDIS_HOST,
        port=REDIS_PORT,
        decode_responses=True,
        socket_connect_timeout=2
    )
    count = client.incr("visit_count")
    return {"total_visits": count}