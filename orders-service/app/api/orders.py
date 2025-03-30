from fastapi import APIRouter, HTTPException
from typing import List

from app.api.models import OrderOut, OrderIn, OrderUpdate
from app.api import db_manager

orders = APIRouter()

@orders.post('/orders/', response_model=OrderOut, status_code=201)
async def create_order(payload: OrderIn):
    order_id = await db_manager.add_order(payload)

    response = {
        'id': order_id,
        **payload.dict()
    }
    
    return response

@orders.get('/orders/{id}/', response_model=OrderOut)
async def get_order(id: int):
    order = await db_manager.get_order(id)
    if not order:
        raise HTTPException(status_code=404, detail="Order not found")
    return order

@orders.get('/orders/', response_model=List[OrderOut])
async def get_orders():
    return await db_manager.get_all_orders()

@orders.put('/orders/{id}/', response_model=OrderOut, status_code=201)
async def update_order(id: int, payload: OrderIn):
    order = await db_manager.get_order(id)
    if not order:
        raise HTTPException(status_code=404, detail="Order not found")
    await db_manager.update_order(id, payload)
    response = {
        'id': id,
        **payload.dict()
    }
    return response

@orders.delete('/orders/{id}/', response_model=OrderOut, status_code=201)
async def delete_order(id: int):
    order = await db_manager.get_order(id)
    if not order:
        raise HTTPException(status_code=404, detail="Order not found")
    await db_manager.delete_order(id)    
    return order