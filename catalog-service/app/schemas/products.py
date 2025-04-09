from pydantic import BaseModel, validator
from typing import List, ClassVar
from app.schemas.categories import CategoryBase


# Base Models
class BaseConfig:
    from_attributes = True


class ProductBase(BaseModel):
    id: int
    name: str
    
    @validator("price", pre="True")
    def validate_price(cls, v):
        if v <= 0:
            raise ValueError("price should be positive value")
        return v
    
    price: float
    category_id: int
    category: CategoryBase

    class Config(BaseConfig):
        pass


# Create Product
class ProductCreate(ProductBase):
    id: ClassVar[int]
    category: ClassVar[CategoryBase]

    class Config(BaseConfig):
        pass

# Update Product
class ProductUpdate(ProductCreate):
    pass


# Get Products
class ProductOut(BaseModel):
    message: str
    data: ProductBase

    class Config(BaseConfig):
        pass


class ProductsOut(BaseModel):
    message: str
    data: List[ProductBase]

    class Config(BaseConfig):
        pass


# Delete Product
class ProductDelete(ProductBase):
    category: ClassVar[CategoryBase]


class ProductOutDelete(BaseModel):
    message: str
    data: ProductDelete