from fastapi import APIRouter, HTTPException
from typing import List

from app.api.models import OrderItemOut, OrderItemIn, OrderItemUpdate
from app.api import db_manager

order_items = APIRouter()

@order_items.post('/order_items/', response_model=OrderItemOut, status_code=201)
async def create_order_item(payload: OrderItemIn):
    order_item_id = await db_manager.add_order_item(payload)

    response = {
        'id': order_item_id,
        **payload.dict()
    }
    
    return response

@order_items.get('/order_items/{id}/', response_model=OrderItemOut)
async def get_order_item(id: int):
    order_item = await db_manager.get_order_item(id)
    if not order_item:
        raise HTTPException(status_code=404, detail="Order item not found")
    return order_item

@order_items.get('/order_items/', response_model=List[OrderItemOut])
async def get_order_items():
    return await db_manager.get_all_order_items()