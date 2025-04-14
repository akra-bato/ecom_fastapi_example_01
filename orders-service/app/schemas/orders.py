from pydantic import BaseModel
from typing import List, Optional
from datetime import datetime
from app.schemas.order_items import OrderItemBase, OrderItemCreate


# Base Config
class BaseConfig:
    from_attributes = True


class OrderBase(BaseModel):
    id: int
    user_id: int
    status: str
    total_sum: float
    created_at: Optional[datetime]
    updated_at: Optional[datetime]
    order_items: List[OrderItemBase]

    class Config(BaseConfig):
        pass


# Create Order
class OrderCreate(BaseModel):
    order_items: List[OrderItemCreate]

    class Config(BaseConfig):
        pass


class OrderOutBase(BaseModel):
    id: int
    user_id: int
    status: str
    total_sum: float
    created_at: Optional[datetime]
    updated_at: Optional[datetime]
    total_sum: float
    order_items: List[OrderItemBase]

    class Config(BaseConfig):
        pass


# Get Orders
class OrderOut(BaseModel):
    message: str
    data: OrderBase

    class Config(BaseConfig):
        pass


class OrdersOut(BaseModel):
    message: str
    data: List[OrderBase]

    class Config(BaseConfig):
        pass


# Update Order
class OrderUpdate(OrderCreate):
    pass


# Delete Order
class OrderOutDelete(BaseModel):
    message: str
    data: OrderOutBase
