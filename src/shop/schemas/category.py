from typing import Optional, Annotated, List
from annotated_types import MaxLen, MinLen
from pydantic import BaseModel, conint


class CategoryCreate(BaseModel):
    name: Annotated[str, MinLen(3), MaxLen(20)]
    parent_id: Optional[Annotated[int, conint(ge=1)]] = None
    depth: Optional[int] = None


class CategoryRead(BaseModel):
    id: int
    name: str
    children: List["CategoryRead"] = []

    class Config:
        from_attributes = True


class CategoryReadWithProductsCount(BaseModel):
    id: int
    name: str
    products_count: int = 0


class CategoryUpdate(BaseModel):
    name: Optional[Annotated[str, MinLen(3), MaxLen(20)]] = None
    parent_id: Optional[Annotated[int, conint(ge=1)]] = None
