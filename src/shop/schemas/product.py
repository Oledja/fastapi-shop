from typing import Optional, Annotated
from annotated_types import MinLen, MaxLen
from pydantic import BaseModel, condecimal
from shop.schemas.category import CategoryRead

PriceType = condecimal(gt=0, max_digits=10, decimal_places=2)


class ProductCreate(BaseModel):
    name: str
    price: PriceType
    category_ids: Optional[list[int]] = []


class ProductRead(BaseModel):
    id: int
    name: str
    price: PriceType

    class Config:
        from_attributes = True


class ProductUpdate(BaseModel):
    name: Optional[Annotated[str, MinLen(3), MaxLen(20)]] = None
    price: Optional[PriceType] = None
    category_ids: Optional[list[int]] = []
