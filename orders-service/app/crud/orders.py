from fastapi import APIRouter, HTTPException
from typing import List

from app.schemas.orders import OrderOut, OrderIn, OrderUpdate
from app.services import catalog

orders = APIRouter()

@orders.post('/orders/', response_model=OrderOut, status_code=201)
async def create_order(payload: OrderIn):
    order_id = await catalog.add_order(payload)
    response = {
        'id': order_id,
        **payload.dict()
    }
    return response

@orders.get('/orders/{id}/', response_model=OrderOut)
async def get_order(id: int):
    order = await catalog.get_order(id)
    if not order:
        raise HTTPException(status_code=404, detail="Order not found")
    return order

@orders.get('/orders/', response_model=List[OrderOut])
async def get_orders():
    return await catalog.get_all_orders()

@orders.put('/orders/{id}/', response_model=OrderOut, status_code=200)
async def update_order(id: int, payload: OrderIn):
    order = await catalog.get_order(id)
    if not order:
        raise HTTPException(status_code=404, detail="Order not found")
    await catalog.update_order(id, payload)
    response = {
        'id': id,
        **payload.dict()
    }
    return response

@orders.delete('/orders/{id}/', status_code=204)
async def delete_order(id: int):
    order = await catalog.get_order(id)
    if not order:
        raise HTTPException(status_code=404, detail="Order not found")
    await catalog.delete_order(id)    
    return None