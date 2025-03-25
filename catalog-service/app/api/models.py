from pydantic import BaseModel
from typing import List, Optional

class ProductIn(BaseModel):
    name: str
    nationality: Optional[str] = None


class ProductOut(ProductIn):
    id: int


class ProductUpdate(ProductIn):
    name: Optional[str] = None


class CategoryIn(BaseModel):
    name: str
    nationality: Optional[str] = None


class CategoryOut(CategoryIn):
    id: int


class CategoryUpdate(CategoryIn):
    name: Optional[str] = None