from itertools import product

from fastapi import HTTPException
from starlette import status

from shop.models import Product
from shop.repositories.product_repository import ProductRepository
from shop.schemas.product import ProductCreate, ProductRead, ProductUpdate
from shop.services.category_service import CategoryService


class ProductService:
    def __init__(
        self, repository: ProductRepository, category_service: CategoryService
    ):
        self.repository = repository
        self.category_service = category_service

    async def create(self, create_dto: ProductCreate) -> ProductRead:
        name = create_dto.name

        if await self.repository.is_exists(name):
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail=f"Product with name '{create_dto.name}' already exists",
            )

        categories = create_dto.category_ids

        if categories:
            if not await self.category_service.all_categories_exist(categories):
                raise HTTPException(
                    status_code=status.HTTP_400_BAD_REQUEST,
                    detail="Some categories do not exist",
                )

        new_product = await self.repository.create(create_dto)
        return self._convert_to_product_read(new_product)

    async def update(self, product_id, update_dto: ProductUpdate) -> ProductRead:
        name = update_dto.name

        if name:
            if await self.repository.is_exists(name):
                raise HTTPException(
                    status_code=status.HTTP_400_BAD_REQUEST,
                    detail=f"Product with name '{update_dto.name}' already exists",
                )

        categories = update_dto.category_ids

        if categories:
            if not await self.category_service.all_categories_exist(categories):
                raise HTTPException(
                    status_code=status.HTTP_400_BAD_REQUEST,
                    detail="Some categories do not exist",
                )

        updated_product = await self.repository.update(product_id, update_dto)
        return self._convert_to_product_read(updated_product)

    async def delete(self, product_id) -> bool:
        product = await self.repository.get_by_id(product_id)

        if product is None:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"Product with id={product_id} not found",
            )

        return await self.repository.delete(product_id)

    async def get_products_for_category(self, category_id: int) -> list[ProductRead]:
        category_ids = await self.category_service.get_category_and_children_ids(
            category_id
        )

        products = await self.repository.get_by_category(category_ids)
        return [self._convert_to_product_read(product) for product in products]

    @staticmethod
    def _convert_to_product_read(product: Product) -> ProductRead:
        return ProductRead(
            id=product.id,
            name=product.name,
            price=product.price,
        )
