from fastapi import APIRouter, Depends, Path, Query
from shop.controllers.deps import get_category_service
from shop.schemas.category import (
    CategoryCreate,
    CategoryUpdate,
    CategoryRead,
    CategoryReadWithProductsCount,
)
from shop.services.category_service import CategoryService

router = APIRouter(prefix="/categories", tags=["categories"])


@router.get("/")
async def get_categories(
    service: CategoryService = Depends(get_category_service),
) -> list[CategoryRead]:
    return await service.get_all()


@router.post("/")
async def create_category(
    category: CategoryCreate, service: CategoryService = Depends(get_category_service)
) -> CategoryRead:
    return await service.create(category)


@router.patch("/{category_id}")
async def update_category(
    category_id: int,
    category: CategoryUpdate,
    service: CategoryService = Depends(get_category_service),
):
    return await service.update(category_id, category)


@router.delete("/{category_id}")
async def delete_category(
    category_id: int = Path(..., ge=1),
    service: CategoryService = Depends(get_category_service),
) -> bool:
    return await service.delete(category_id)


@router.get("/by-products")
async def get_category_for_products(
    product_ids: list[int] = Query(..., description="IDs of products"),
    service: CategoryService = Depends(get_category_service),
) -> list[CategoryRead]:
    return await service.get_categories_for_products(product_ids)


@router.get("/products-count")
async def get_products_count_by_categories(
    category_ids: list[int] = Query(..., description="IDs of categories"),
    service: CategoryService = Depends(get_category_service),
):
    return await service.get_products_count_by_categories(category_ids)


@router.get("/products-total-count")
async def get_products_count_by_categories(
    category_ids: list[int] = Query(..., description="IDs of categories"),
    service: CategoryService = Depends(get_category_service),
):
    return await service.get_total_unique_products_by_categories(category_ids)
