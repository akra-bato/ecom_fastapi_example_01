from fastapi import APIRouter, HTTPException
from typing import List

from app.api.models import ProductOut, ProductIn, ProductUpdate
from app.api import db_manager

products = APIRouter()

@products.post('/products/', response_model=ProductOut, status_code=201)
async def create_product(payload: ProductIn):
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

@products.put('/products/{id}/', response_model=ProductOut, status_code=201)
async def update_product(id: int, payload: ProductIn):
    product = await db_manager.get_product(id)
    if not product:
        raise HTTPException(status_code=404, detail="Product not found")
    await db_manager.update_product(id, payload)
    response = {
        'id': id,
        **payload.dict()
    }
    return response

@products.delete('/products/{id}/', response_model=ProductOut, status_code=201)
async def delete_product(id: int):
    product = await db_manager.get_product(id)
    if not product:
        raise HTTPException(status_code=404, detail="Product not found")
    await db_manager.delete_product(id)    
    return product