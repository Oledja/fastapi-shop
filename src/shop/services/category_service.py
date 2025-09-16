from fastapi import HTTPException, status
from shop.core.config import settings
from shop.repositories.category_repository import CategoryRepository
from shop.models.category import Category
from shop.schemas.category import (
    CategoryCreate,
    CategoryUpdate,
    CategoryRead,
    CategoryReadWithProductsCount,
)


class CategoryService:
    def __init__(self, repository: CategoryRepository):
        self.repository = repository

    async def get_all(self) -> list[CategoryRead]:
        categories: list[Category] = await self.repository.get_all()

        return self._build_category_tree(categories)

    async def create(self, create_dto: CategoryCreate) -> CategoryRead:
        name = create_dto.name
        candidate = await self.repository.get_by_name(name)

        if candidate:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail=f"Category with name '{create_dto.name}' already exists",
            )

        parent_id = create_dto.parent_id

        if parent_id:
            parent = await self.repository.get_by_id(parent_id)

            if parent is None:
                raise HTTPException(
                    status_code=status.HTTP_400_BAD_REQUEST,
                    detail=f"Parent category with id {parent_id} does not exist",
                )

            create_dto.parent_id = parent.id
            create_dto.depth = parent.depth + 1

            if create_dto.depth > settings.max_depth:
                raise HTTPException(
                    status_code=status.HTTP_400_BAD_REQUEST,
                    detail=f"Category nesting cannot be deeper than {settings.max_depth} levels",
                )

        new_category = await self.repository.create(create_dto)

        return CategoryService._convert_to_category_read(new_category)

    async def update(
        self, category_id: int, update_dto: CategoryUpdate
    ) -> CategoryRead:
        name = update_dto.name

        if await self.repository.is_exists(name):
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail=f"Category with name '{name}' already exists",
            )

        parent_id = update_dto.parent_id

        if await self.repository.get_by_id(parent_id) is None:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail=f"Invalid parent_id={parent_id}: category does not exist",
            )

        category = await self.repository.update(category_id, update_dto)

        if category is None:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail=f"Category with id '{category_id}' does not exist",
            )

        return CategoryService._convert_to_category_read(category)

    async def delete(self, category_id: int) -> bool:
        category = await self.repository.get_by_id(category_id)

        if category is None:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"Category with id={category_id} not found",
            )

        subcategories = await self.repository.get_categories_deeper_than(category.depth)
        categories_tree = CategoryService._build_category_tree(
            [category] + subcategories, category_id
        )

        categories_ids = CategoryService._collect_category_ids(categories_tree)
        result = await self.repository.delete(categories_ids)

        return result

    async def get_categories_for_products(
        self, product_ids: list[int]
    ) -> list[CategoryRead]:
        if not product_ids:
            return []

        categories: list[Category] = await self.repository.get_categories_for_products(
            product_ids
        )
        return [self._convert_to_category_read(cat) for cat in categories]

    async def all_categories_exist(self, category_ids: list[int]) -> bool:
        return await self.repository.all_categories_exist(category_ids)

    async def get_category_and_children_ids(self, category_id: int) -> list[int]:
        category = await self.repository.get_by_id(category_id)

        if category is None:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"Category with id={category_id} not found",
            )

        categories = await self.repository.get_categories_deeper_than(category.depth)
        tree = CategoryService._build_category_tree(
            [category] + categories, category_id
        )
        categories_ids = CategoryService._collect_category_ids(tree)

        return categories_ids

    async def get_products_count_by_categories(
        self, category_ids: list[int]
    ) -> list[CategoryReadWithProductsCount]:
        if not await self.all_categories_exist(category_ids):
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Some categories do not exist",
            )

        result = []

        for category_id in category_ids:
            current_category = await self.repository.get_by_id(category_id)
            subcategories = await self.get_category_and_children_ids(category_id)
            products_count = await self.repository.get_total_products_by_categories(
                subcategories
            )
            result.append(
                CategoryReadWithProductsCount(
                    id=category_id,
                    name=current_category.name,
                    products_count=products_count,
                )
            )

        return result

    async def get_total_unique_products_by_categories(
        self, category_ids: list[int]
    ) -> int:
        if not await self.all_categories_exist(category_ids):
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Some categories do not exist",
            )

        return await self.repository.get_total_products_by_categories(category_ids)

    @staticmethod
    def _convert_to_category_read(category: Category) -> CategoryRead:
        return CategoryRead(
            id=category.id,
            name=category.name,
            children=[],
        )

    @staticmethod
    def _build_category_tree(
        categories: list[Category], root_id: int | None = None
    ) -> list[CategoryRead]:
        node_map: dict[int, CategoryRead] = {}

        for cat in categories:
            node_map[cat.id] = CategoryService._convert_to_category_read(cat)

        root_nodes: list[CategoryRead] = []

        for cat in categories:
            node = node_map[cat.id]

            if cat.parent_id is None:
                root_nodes.append(node)
            else:
                parent = node_map.get(cat.parent_id)
                if parent:
                    parent.children.append(node)

        if root_id is not None:
            root_node = node_map.get(root_id)
            return [root_node] if root_node else []

        return root_nodes

    @staticmethod
    def _collect_category_ids(tree: list[CategoryRead]) -> list[int]:
        ids: list[int] = []

        def _recurse(nodes: list[CategoryRead]):
            for node in nodes:
                ids.append(node.id)
                if node.children:
                    _recurse(node.children)

        _recurse(tree)
        return ids
