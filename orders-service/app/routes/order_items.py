from fastapi.security import HTTPBearer
from fastapi.security.http import HTTPAuthorizationCredentials
from fastapi import APIRouter, Depends, Query, status
from typing import List
import httpx

from app.models.order_items import OrderItem
from app.db.session import database
from app.schemas.order_items import OrderItemBase, OrderItemOut, OrderItemUpdate

from shared.utils import fetch_category_info


auth_scheme = HTTPBearer()

order_items = APIRouter(prefix='/api/v1/orders', tags=['order_items'])

# Get All Order Items
@order_items.get(
    '/order_items/',
    summary="Get All Order Items", 
    response_model=List[OrderItemOut],
    status_code=status.HTTP_200_OK)
async def get_order_items():
    query = OrderItem.__table__.select()
    return await database.fetch_all(query=query)

# Get Order Items By ID
@order_items.get('/order_items/{id}/', response_model=OrderItemOut)
async def get_order_item(id: int):
    query = OrderItem.__table__.select().where(OrderItem.__table__.c.id == id)
    order_item = await database.fetch_one(query=query)
    if not order_item:
        raise HTTPException(status_code=404, detail="Order items not found")
    return order_item

# Create New Order Items
@order_items.post('/order_items/', response_model=OrderItemOut, status_code=201)
async def create_order_item(payload: OrderItemBase):
    category_id = payload.category_id
    try:
        category = await fetch_category_info(category_id)
    except httpx.HTTPStatusError:
        raise HTTPException(status_code=404, detail=f"Category {category_id} not found")
    query = OrderItem.__table__.insert().values(**payload.dict())
    order_item_id = await database.execute(query=query)
    response = {
        'id': order_item_id,
        **payload.dict()
    }
    return response

# Update Existing Order Items By ID
@order_items.put('/order_items/{id}/', response_model=OrderItemOut, status_code=200)
async def update_order_item(id: int, payload: OrderItemBase):
    query = OrderItem.__table__.select().where(OrderItem.__table__.c.id == id)
    order_item = await database.fetch_one(query=query)
    if not order_item:
        raise HTTPException(status_code=404, detail="Order items not found")
    category_id = payload.category_id
    try:
        category = await fetch_category_info(category_id)
    except httpx.HTTPStatusError:
        raise HTTPException(status_code=404, detail=f"Category {category_id} not found")
    query = OrderItem.__table__.update().where(OrderItem.__table__.c.id == id).values(**payload.dict())
    await database.execute(query=query) 
    response = {
        'id': id,
        **payload.dict()
    }
    return response

# Delete Order Items By ID
@order_items.delete('/order_items/{id}/', status_code=204)
async def delete_order_item(id: int):
    query = OrderItem.__table__.select().where(OrderItem.__table__.c.id == id)
    order_item = await database.fetch_one(query=query)
    if not order_item:
        raise HTTPException(status_code=404, detail="Order_items not found")
    query = OrderItem.__table__.delete().where(OrderItem.__table__.c.id == id)
    await database.execute(query=query)    
    return None