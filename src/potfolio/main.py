from fastapi import FastAPI
from .routers.api import api_router

app = FastAPI(
    title="aashesh portfolio",
    version="1.0",
    description="Backend API for my personal portfolio"
)

app.include_router(api_router)
