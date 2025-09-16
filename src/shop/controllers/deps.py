from fastapi import Depends
from shop.db import db_helper
from sqlalchemy.ext.asyncio import AsyncSession
from shop.repositories.category_repository import CategoryRepository
from shop.services.category_service import CategoryService
from shop.repositories.product_repository import ProductRepository
from shop.services.product_service import ProductService


async def get_db() -> AsyncSession:
    async with db_helper.session_factory() as session:
        yield session


async def get_category_service(db: AsyncSession = Depends(get_db)):
    repo = CategoryRepository(db)
    yield CategoryService(repo)


async def get_product_service(
    db: AsyncSession = Depends(get_db),
    category_service: CategoryService = Depends(get_category_service),
):
    repo = ProductRepository(db)
    yield ProductService(repo, category_service)
