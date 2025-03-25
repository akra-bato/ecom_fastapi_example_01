from pydantic import BaseModel
from typing import List, Optional

class OrderIn(BaseModel):
    name: str
    nationality: Optional[str] = None


class OrderOut(OrderIn):
    id: int


class OrderUpdate(OrderIn):
    name: Optional[str] = None


class OrderItemIn(BaseModel):
    name: str
    nationality: Optional[str] = None


class OrderItemOut(OrderItemIn):
    id: int


class OrderItemUpdate(OrderItemIn):
    name: Optional[str] = None