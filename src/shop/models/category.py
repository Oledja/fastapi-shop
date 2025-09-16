from typing import Optional, List
from sqlalchemy import Column, Integer, String, ForeignKey, Boolean, Text
from .base import Base


class Category(Base):
    __tablename__ = "categories"

    name: str = Column(String(100), nullable=False)
    parent_id: Optional[int] = Column(
        Integer, ForeignKey("categories.id"), nullable=True
    )
    is_deleted: bool = Column(Boolean, default=False)
    depth: int = Column(Integer, default=0, nullable=False)
