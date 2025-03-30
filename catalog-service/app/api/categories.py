from fastapi import APIRouter, HTTPException
from typing import List

from app.api.models import CategoryOut, CategoryIn, CategoryUpdate
from app.api import db_manager

categories = APIRouter()

@categories.post('/categories/', response_model=CategoryOut, status_code=201)
async def create_category(payload: CategoryIn):
    category_id = await db_manager.add_category(payload)

    response = {
        'id': category_id,
        **payload.dict()
    }
    
    return response

@categories.get('/categories/{id}/', response_model=CategoryOut)
async def get_category(id: int):
    category = await db_manager.get_category(id)
    if not category:
        raise HTTPException(status_code=404, detail="Category not found")
    return category

@categories.get('/categories/', response_model=List[CategoryOut])
async def get_categories():
    return await db_manager.get_all_categories()

@categories.put('/categories/{id}/', response_model=CategoryOut, status_code=201)
async def update_category(id: int, payload: CategoryIn):
    category = await db_manager.get_category(id)
    if not category:
        raise HTTPException(status_code=404, detail="Category not found")
    await db_manager.update_category(id, payload)
    response = {
        'id': id,
        **payload.dict()
    }
    return response

@categories.delete('/categories/{id}/', response_model=CategoryOut, status_code=201)
async def delete_category(id: int):
    category = await db_manager.get_category(id)
    if not category:
        raise HTTPException(status_code=404, detail="Category not found")
    await db_manager.delete_category(id)    
    return category