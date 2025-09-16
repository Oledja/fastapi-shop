from sqlalchemy import select, update, func
from sqlalchemy.ext.asyncio import AsyncSession
from shop.schemas.category import CategoryCreate, CategoryUpdate
from shop.models import Category, product_categories, Product


class CategoryRepository:
    def __init__(self, db: AsyncSession):
        self.db = db

    async def get_all(self) -> list[Category]:
        stmt = select(Category).where(Category.is_deleted.is_(False))
        result = await self.db.execute(stmt)
        categories = result.scalars().all()

        return list(categories)

    async def get_by_id(self, category_id: int) -> Category | None:
        stmt = select(Category).where(
            Category.id == category_id,
            Category.is_deleted.is_(False),
        )
        result = await self.db.execute(stmt)
        category = result.scalar_one_or_none()

        return category

    async def get_by_name(self, category_name: str) -> Category | None:
        stmt = select(Category).where(
            Category.name == category_name,
            Category.is_deleted.is_(False),
        )
        result = await self.db.execute(stmt)

        return result.scalars().first()

    async def create(self, create_dto: CategoryCreate) -> Category:
        category = Category(**create_dto.model_dump())
        self.db.add(category)
        await self.db.commit()
        await self.db.refresh(category)

        return category

    async def update(
        self, category_id: int, update_dto: CategoryUpdate
    ) -> Category | None:
        category = await self.get_by_id(category_id)

        if category is None or category.is_deleted:
            return None

        update_data = update_dto.model_dump(exclude_unset=True)

        for field, value in update_data.items():
            setattr(category, field, value)

        self.db.add(category)
        await self.db.commit()
        await self.db.refresh(category)

        return category

    async def delete(self, category_ids: list[int]) -> bool:
        stmt = (
            update(Category)
            .where(Category.id.in_(category_ids))
            .values(is_deleted=True)
        )
        result = await self.db.execute(stmt)
        await self.db.commit()

        updated_rows = int(result.rowcount or 0)
        return updated_rows > 0

    async def get_categories_deeper_than(self, depth: int) -> list[Category]:
        stmt = select(Category).where(
            Category.depth > depth,
            Category.is_deleted.is_(False),
        )
        result = await self.db.execute(stmt)
        return list(result.scalars().all())

    async def get_categories_for_products(
        self, product_ids: list[int]
    ) -> list[Category]:
        if not product_ids:
            return []

        result = await self.db.execute(
            select(Category)
            .join(product_categories, Category.id == product_categories.c.category_id)
            .where(product_categories.c.product_id.in_(product_ids))
            .distinct()
        )
        categories = result.scalars().all()
        return list(categories)

    async def get_total_products_by_categories(self, category_ids: list[int]) -> int:
        if not category_ids:
            return 0

        result = await self.db.execute(
            select(func.count(func.distinct(Product.id)))
            .join(product_categories, Product.id == product_categories.c.product_id)
            .where(product_categories.c.category_id.in_(category_ids))
            .where(Product.is_deleted == False)
        )

        total_count = result.scalar() or 0
        return total_count

    async def is_exists(self, name: str) -> bool:
        result = await self.db.execute(
            select(Category.id).where(
                Category.name == name,
                Category.is_deleted.is_(False),
            )
        )

        return result.scalar() is not None

    async def all_categories_exist(self, category_ids: list[int]) -> bool:
        if not category_ids:
            return True

        result = await self.db.execute(
            select(Category.id).where(
                Category.id.in_(category_ids),
                Category.is_deleted == False,
            )
        )
        existing_ids = {category_id for category_id in result.scalars().all()}

        return set(category_ids).issubset(existing_ids)
