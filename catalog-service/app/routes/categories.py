from fastapi import APIRouter, HTTPException
from typing import List
import httpx

from app.models.db import Categories, database
from app.schemas.categories import CategoryOut, CategoryIn, CategoryUpdate

from shared.utils import fetch_category_info

categories = APIRouter(prefix='/api/v1/catalog', tags=['categories'])

# Get All Categories
@categories.get('/categories/', response_model=List[CategoryOut])
async def get_categories():
    query = Categories.__table__.select()
    return await database.fetch_all(query=query)

# Get Category By ID
@categories.get('/categories/{id}/', response_model=CategoryOut)
async def get_product(id: int):
    query = Categories.__table__.select().where(Categories.__table__.c.id == id)
    product = await database.fetch_one(query=query)
    if not product:
        raise HTTPException(status_code=404, detail="Category not found")
    return product

# Create New Category
@categories.post('/categories/', response_model=CategoryOut, status_code=201)
async def create_product(payload: CategoryIn):
    category_id = payload.category_id
    try:
        category = await fetch_category_info(category_id)
    except httpx.HTTPStatusError:
        raise HTTPException(status_code=404, detail=f"Category {category_id} not found")
    query = Categories.__table__.insert().values(**payload.dict())
    product_id = await database.execute(query=query)
    response = {
        'id': product_id,
        **payload.dict()
    }
    return response

# Update Existing Category By ID
@categories.put('/categories/{id}/', response_model=CategoryOut, status_code=200)
async def update_product(id: int, payload: CategoryIn):
    query = Categories.__table__.select().where(Categories.__table__.c.id == id)
    product = await database.fetch_one(query=query)
    if not product:
        raise HTTPException(status_code=404, detail="Category not found")
    category_id = payload.category_id
    try:
        category = await fetch_category_info(category_id)
    except httpx.HTTPStatusError:
        raise HTTPException(status_code=404, detail=f"Category {category_id} not found")
    query = Categories.__table__.update().where(Categories.__table__.c.id == id).values(**payload.dict())
    await database.execute(query=query) 
    response = {
        'id': id,
        **payload.dict()
    }
    return response

# Delete Category By ID
@categories.delete('/categories/{id}/', status_code=204)
async def delete_product(id: int):
    query = Categories.__table__.select().where(Categories.__table__.c.id == id)
    product = await database.fetch_one(query=query)
    if not product:
        raise HTTPException(status_code=404, detail="Category not found")
    query = Categories.__table__.delete().where(Categories.__table__.c.id == id)
    await database.execute(query=query)    
    return None
