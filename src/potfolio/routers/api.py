from fastapi import APIRouter

from .admin.admin import admin_router
from .portfolio import portfolio_router

api_router = APIRouter()

api_router.include_router(admin_router, prefix="/admin")

api_router.include_router(portfolio_router)

