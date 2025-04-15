from pydantic import BaseModel
from typing import List, Optional, ClassVar


# Base Models
class BaseConfig:
    from_attributes = True


class OrderItemBase(BaseModel):
    id: int
    product_id: int
    price_at_time: Optional[float]
    quantity: int

    class Config(BaseConfig):
        pass


# Create Order Item
class OrderItemCreate(BaseModel):
    product_id: int
    price_at_time: Optional[float]
    quantity: int

    class Config(BaseConfig):
        pass    
    

# Update Order Item
class OrderItemUpdate(OrderItemCreate):
    pass


# Get Order Items
class OrderItemOut(BaseModel):
    message: str
    data: OrderItemBase

    class Config(BaseConfig):
        pass  


class OrderItemsOut(BaseModel):
    message: str
    data: List[OrderItemBase]
    
    class Config(BaseConfig):
        pass 


# Delete Order Item
class OrderItemDelete(OrderItemBase):
    pass

class OrderItemOutDelete(BaseModel):
    message: str
    data: OrderItemDelete