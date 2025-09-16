from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from shop.schemas.product import ProductCreate, ProductUpdate
from shop.models import Product, product_categories


class ProductRepository:
    def __init__(self, db: AsyncSession):
        self.db = db

    async def create(self, create_dto: ProductCreate) -> Product:
        categories = create_dto.category_ids or []
        product = Product(
            name=create_dto.name,
            price=create_dto.price,
        )

        self.db.add(product)
        await self.db.commit()
        await self.db.refresh(product)

        if categories:
            await self.db.execute(
                product_categories.insert(),
                [
                    {"product_id": product.id, "category_id": cat_id}
                    for cat_id in categories
                ],
            )
            await self.db.commit()

        return product

    async def update(
        self, product_id: int, update_dto: ProductUpdate
    ) -> Product | None:
        result = await self.db.execute(
            select(Product).where(Product.id == product_id, Product.is_deleted == False)
        )
        product = result.scalars().first()
        update_data = update_dto.model_dump(exclude_unset=True)

        if "name" in update_data:
            product.name = update_data["name"]
        if "price" in update_data:
            product.price = update_data["price"]

        self.db.add(product)
        await self.db.commit()
        await self.db.refresh(product)

        categories = update_dto.category_ids or []

        if categories:
            result = await self.db.execute(
                select(product_categories.c.category_id).where(
                    product_categories.c.product_id == product.id
                )
            )
            current_categories = set(result.scalars().all())
            new_categories = set(categories)

            to_delete = current_categories - new_categories
            to_add = new_categories - current_categories

            if to_delete:
                await self.db.execute(
                    product_categories.delete().where(
                        (product_categories.c.product_id == product.id)
                        & (product_categories.c.category_id.in_(to_delete))
                    )
                )

            if to_add:
                await self.db.execute(
                    product_categories.insert(),
                    [
                        {"product_id": product.id, "category_id": cat_id}
                        for cat_id in to_add
                    ],
                )

            await self.db.commit()

        return product

    async def delete(self, product_id: int) -> bool:
        result = await self.db.execute(
            select(Product).where(Product.id == product_id, Product.is_deleted == False)
        )
        product = result.scalars().first()

        if not product:
            return False

        product.is_deleted = True
        self.db.add(product)
        await self.db.commit()

        return True

    async def get_by_category(self, category_ids: list[int]) -> list[Product]:
        if not category_ids:
            return []

        result = await self.db.execute(
            select(Product)
            .distinct()
            .join(product_categories, Product.id == product_categories.c.product_id)
            .where(product_categories.c.category_id.in_(category_ids))
            .where(Product.is_deleted == False)
        )
        products = result.scalars().all()
        return list(products)

    async def get_by_id(self, product_id: int) -> Product | None:
        result = await self.db.execute(
            select(Product).where(Product.id == product_id, Product.is_deleted == False)
        )
        return result.scalars().first()

    async def is_exists(self, name: str) -> bool:
        result = await self.db.execute(
            select(Product.id).where(
                Product.name == name,
                Product.is_deleted.is_(False),
            )
        )

        return result.scalar() is not None
