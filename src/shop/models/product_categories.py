from sqlalchemy import Table, Column, ForeignKey
from .base import Base

product_categories = Table(
    "product_categories",
    Base.metadata,
    Column(
        "product_id", ForeignKey("products.id", ondelete="CASCADE"), primary_key=True
    ),
    Column(
        "category_id", ForeignKey("categories.id", ondelete="CASCADE"), primary_key=True
    ),
)
