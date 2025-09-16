from fastapi import APIRouter, Depends, Query

from shop.controllers.deps import get_product_service
from shop.schemas.product import ProductCreate, ProductRead, ProductUpdate
from shop.services.product_service import ProductService

router = APIRouter(prefix="/products", tags=["products"])


@router.post("/")
async def create_product(
    product: ProductCreate,
    service: ProductService = Depends(get_product_service),
) -> ProductRead:
    return await service.create(product)


@router.patch("/{product_id}")
async def update_product(
    product_id: int,
    product: ProductUpdate,
    service: ProductService = Depends(get_product_service),
) -> ProductRead:
    return await service.update(product_id, product)


@router.delete("/{product_id}")
async def delete_product(
    product_id: int,
    service: ProductService = Depends(get_product_service),
) -> bool:
    return await service.delete(product_id)


@router.get("/by-category/{category_id}")
async def get_products_by_category(
    category_id: int,
    service: ProductService = Depends(get_product_service),
) -> list[ProductRead]:
    return await service.get_products_for_category(category_id)
