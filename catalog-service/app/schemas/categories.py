from pydantic import BaseModel, validator
from typing import List

class CategoryBase(BaseModel):
    id: int
    name: str


class CategoryCreate(BaseModel):
    name: str


class CategoryUpdate(BaseModel):
    name: str


class CategoryOut(CategoryBase):
    id: int
    data: CategoryBase


class CategoryOut(BaseModel):
    message: str
    data: CategoryBase


class CategoriesOut(BaseModel):
    message: str
    data: List[CategoryBase]


class CategoryDelete(BaseModel):
    id: int
    name: str


class CategoryOutDelete(BaseModel):
    message: str
    data: CategoryDelete