from fastapi import APIRouter, HTTPException
from typing import List
import httpx

from app.api.models import OrderItemOut, OrderItemIn, OrderItemUpdate
from app.api import db_manager

CATALOG_SERVICE_URL = "http://catalog_service:8000/api/v1/catalog"

async def fetch_product_info(product_id: int) -> dict:
    async with httpx.AsyncClient() as client:
        response = await client.get(f"{CATALOG_SERVICE_URL}/products/{product_id}/")
        print("URL: ", f"{CATALOG_SERVICE_URL}/products/{product_id}/")
        response.raise_for_status()
        return response.json()
    
order_items = APIRouter()

@order_items.post('/order_items/', response_model=OrderItemOut, status_code=201)
async def create_order_item(payload: OrderItemIn):
    product_id = payload.product_id
    try:
        product = await fetch_product_info(product_id)
    except httpx.HTTPStatusError:
        raise HTTPException(status_code=404, detail=f"Product {product_id} not found")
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

@order_items.put('/order_items/{id}/', response_model=OrderItemOut, status_code=200)
async def update_order_item(id: int, payload: OrderItemIn):
    order_item = await db_manager.get_order_item(id)
    if not order_item:
        raise HTTPException(status_code=404, detail="Order not found")
    product_id = payload.product_id
    try:
        product = await fetch_product_info(product_id)
    except httpx.HTTPStatusError:
        raise HTTPException(status_code=404, detail=f"Product {product_id} not found")
    await db_manager.update_order_item(id, payload)
    response = {
        'id': id,
        **payload.dict()
    }
    return response

@order_items.delete('/order_items/{id}/', status_code=204)
async def delete_order_item(id: int):
    order_item = await db_manager.get_order_item(id)
    if not order_item:
        raise HTTPException(status_code=404, detail="Order not found")
    await db_manager.delete_order_item(id)    
    return None