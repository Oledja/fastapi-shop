from fastapi import APIRouter
from .category_routes import router as category_router
from .product_routes import router as product_router

api_router = APIRouter()
api_router.include_router(category_router)
api_router.include_router(product_router)