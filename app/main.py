from fastapi import FastAPI
from app.api.routes import router

app = FastAPI(
    title="Weather Data API",
    description="API to access weather observations and yearly statistics",
    version="1.0.0",
)

app.include_router(router, prefix="/api")