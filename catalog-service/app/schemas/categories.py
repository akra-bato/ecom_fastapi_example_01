from pydantic import BaseModel
from typing import List, Optional

class CategoryIn(BaseModel):
    name: str


class CategoryOut(CategoryIn):
    id: int


class CategoryUpdate(CategoryIn):
    name: Optional[str] = None