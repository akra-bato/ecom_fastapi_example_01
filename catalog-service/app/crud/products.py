from fastapi import APIRouter, HTTPException
from typing import List
import httpx, os

from app.schemas.products import ProductOut, ProductIn, ProductUpdate
from app.services import catalog

from shared.utils import fetch_category_info

products = APIRouter()
    
@products.post('/products/', response_model=ProductOut, status_code=201)
async def create_product(payload: ProductIn):
    category_id = payload.category_id
    try:
        category = await fetch_category_info(category_id)
    except httpx.HTTPStatusError:
        raise HTTPException(status_code=404, detail=f"Category {category_id} not found")
    product_id = await catalog.add_product(payload)
    response = {
        'id': product_id,
        **payload.dict()
    }
    return response

@products.get('/products/{id}/', response_model=ProductOut)
async def get_product(id: int):
    product = await catalog.get_product(id)
    if not product:
        raise HTTPException(status_code=404, detail="Product not found")
    return product

@products.get('/products/', response_model=List[ProductOut])
async def get_products():
    return await catalog.get_all_products()

@products.put('/products/{id}/', response_model=ProductOut, status_code=200)
async def update_product(id: int, payload: ProductIn):
    product = await catalog.get_product(id)
    if not product:
        raise HTTPException(status_code=404, detail="Product not found")
    category_id = payload.category_id
    try:
        category = await fetch_category_info(category_id)
    except httpx.HTTPStatusError:
        raise HTTPException(status_code=404, detail=f"Category {category_id} not found")
    await catalog.update_product(id, payload)
    response = {
        'id': id,
        **payload.dict()
    }
    return response

@products.delete('/products/{id}/', status_code=204)
async def delete_product(id: int):
    product = await catalog.get_product(id)
    if not product:
        raise HTTPException(status_code=404, detail="Product not found")
    await catalog.delete_product(id)    
    return None