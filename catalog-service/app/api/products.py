from fastapi import APIRouter, HTTPException
from typing import List
import httpx, os

from app.api.models import ProductOut, ProductIn, ProductUpdate
from app.api import db_manager

from shared.utils import fetch_category_info

CATALOG_SERVICE_URL = os.getenv('CATALOG_SERVICE_URL')

products = APIRouter()

# async def fetch_category_info(category_id: int) -> dict:
#     async with httpx.AsyncClient() as client:
#         response = await client.get(f"{CATALOG_SERVICE_URL}/categories/{category_id}/")
#         response.raise_for_status()
#         return response.json()
    
@products.post('/products/', response_model=ProductOut, status_code=201)
async def create_product(payload: ProductIn):
    category_id = payload.category_id
    try:
        category = await fetch_category_info(category_id)
    except httpx.HTTPStatusError:
        raise HTTPException(status_code=404, detail=f"Category {category_id} not found")
    product_id = await db_manager.add_product(payload)
    response = {
        'id': product_id,
        **payload.dict()
    }
    return response

@products.get('/products/{id}/', response_model=ProductOut)
async def get_product(id: int):
    product = await db_manager.get_product(id)
    if not product:
        raise HTTPException(status_code=404, detail="Product not found")
    return product

@products.get('/products/', response_model=List[ProductOut])
async def get_products():
    return await db_manager.get_all_products()

@products.put('/products/{id}/', response_model=ProductOut, status_code=200)
async def update_product(id: int, payload: ProductIn):
    product = await db_manager.get_product(id)
    if not product:
        raise HTTPException(status_code=404, detail="Product not found")
    category_id = payload.category_id
    try:
        category = await fetch_category_info(category_id)
    except httpx.HTTPStatusError:
        raise HTTPException(status_code=404, detail=f"Category {category_id} not found")
    await db_manager.update_product(id, payload)
    response = {
        'id': id,
        **payload.dict()
    }
    return response

@products.delete('/products/{id}/', status_code=204)
async def delete_product(id: int):
    product = await db_manager.get_product(id)
    if not product:
        raise HTTPException(status_code=404, detail="Product not found")
    await db_manager.delete_product(id)    
    return None