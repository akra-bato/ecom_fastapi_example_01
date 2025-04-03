from fastapi import APIRouter, HTTPException
from typing import List
import httpx

from app.models.db import Products, database
from app.schemas.products import ProductIn, ProductOut, ProductUpdate

from shared.utils import fetch_category_info

products = APIRouter(prefix='/api/v1/catalog', tags=['products'])

# Get All Products
@products.get('/products/', response_model=List[ProductOut])
async def get_products():
    query = Products.__table__.select()
    return await database.fetch_all(query=query)

# Get Product By ID
@products.get('/products/{id}/', response_model=ProductOut)
async def get_product(id: int):
    query = Products.__table__.select().where(Products.__table__.c.id == id)
    product = await database.fetch_one(query=query)
    if not product:
        raise HTTPException(status_code=404, detail="Product not found")
    return product

# Create New Product
@products.post('/products/', response_model=ProductOut, status_code=201)
async def create_product(payload: ProductIn):
    category_id = payload.category_id
    try:
        category = await fetch_category_info(category_id)
    except httpx.HTTPStatusError:
        raise HTTPException(status_code=404, detail=f"Category {category_id} not found")
    query = Products.__table__.insert().values(**payload.dict())
    product_id = await database.execute(query=query)
    response = {
        'id': product_id,
        **payload.dict()
    }
    return response

# Update Existing Product By ID
@products.put('/products/{id}/', response_model=ProductOut, status_code=200)
async def update_product(id: int, payload: ProductIn):
    query = Products.__table__.select().where(Products.__table__.c.id == id)
    product = await database.fetch_one(query=query)
    if not product:
        raise HTTPException(status_code=404, detail="Product not found")
    category_id = payload.category_id
    try:
        category = await fetch_category_info(category_id)
    except httpx.HTTPStatusError:
        raise HTTPException(status_code=404, detail=f"Category {category_id} not found")
    query = Products.__table__.update().where(Products.__table__.c.id == id).values(**payload.dict())
    await database.execute(query=query) 
    response = {
        'id': id,
        **payload.dict()
    }
    return response

# Delete Product By ID
@products.delete('/products/{id}/', status_code=204)
async def delete_product(id: int):
    query = Products.__table__.select().where(Products.__table__.c.id == id)
    product = await database.fetch_one(query=query)
    if not product:
        raise HTTPException(status_code=404, detail="Product not found")
    query = Products.__table__.delete().where(Products.__table__.c.id == id)
    await database.execute(query=query)    
    return None
