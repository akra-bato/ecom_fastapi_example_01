from pydantic import BaseModel
from typing import List, Optional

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

