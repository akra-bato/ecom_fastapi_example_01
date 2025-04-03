from fastapi import APIRouter, HTTPException, Response
from typing import List

from app.schemas.categories import CategoryOut, CategoryIn, CategoryUpdate
from app.services import catalog

categories = APIRouter()

@categories.post('/categories/', response_model=CategoryOut, status_code=201)
async def create_category(payload: CategoryIn):
    category_id = await catalog.add_category(payload)
    response = {
        'id': category_id,
        **payload.dict()
    }
    return response

@categories.get('/categories/{id}/', response_model=CategoryOut)
async def get_category(id: int):
    category = await catalog.get_category(id)
    if not category:
        raise HTTPException(status_code=404, detail="Category not found")
    return category

@categories.get('/categories/', response_model=List[CategoryOut])
async def get_categories():
    return await catalog.get_all_categories()

@categories.put('/categories/{id}/', response_model=CategoryOut, status_code=200)
async def update_category(id: int, payload: CategoryIn):
    category = await catalog.get_category(id)
    if not category:
        raise HTTPException(status_code=404, detail="Category not found")
    await catalog.update_category(id, payload)
    response = {
        'id': id,
        **payload.dict()
    }
    return response

@categories.delete('/categories/{id}/', status_code=204)
async def delete_category(id: int):
    category = await catalog.get_category(id)
    if not category:
        raise HTTPException(status_code=404, detail="Category not found")
    await catalog.delete_category(id) 
    return None