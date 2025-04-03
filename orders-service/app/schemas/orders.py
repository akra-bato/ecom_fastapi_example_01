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



