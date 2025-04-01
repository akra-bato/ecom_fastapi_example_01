from pydantic import BaseModel
from typing import List, Optional
from datetime import datetime

class OrderIn(BaseModel):
    user_id: int
    status: str
    total_price: float
    created_at: datetime
    updated_at: datetime


class OrderOut(OrderIn):
    id: int


class OrderUpdate(OrderIn):
    user_id: Optional[int] = None
    status: Optional[str] = None
    total_price: Optional[str] = None
    created_at: Optional[datetime] = None
    updated_at: Optional[datetime] = None


class OrderItemIn(BaseModel):
    order_id: int
    product_id: int
    quantity: int
    price_at_moment: float


class OrderItemOut(OrderItemIn):
    id: int


class OrderItemUpdate(OrderItemIn):
    order_id: Optional[int] = None
    product_id: Optional[int] = None
    quantity: Optional[int] = None
    price_at_moment: Optional[float] = None


class UserIn(BaseModel):
    username: str
    # другие поля пользователя, если нужны
