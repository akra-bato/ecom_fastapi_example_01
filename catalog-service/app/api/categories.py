from fastapi import APIRouter, HTTPException
from typing import List

from app.api.models import CategoryOut, CategoryIn, CategoryUpdate
from app.api import db_manager

categories = APIRouter()

@categories.post('/', response_model=CategoryOut, status_code=201)
async def create_cast(payload: CategoryIn):
    cast_id = await db_manager.add_cast(payload)

    response = {
        'id': cast_id,
        **payload.dict()
    }
    
    return response

@categories.get('/{id}/', response_model=CategoryOut)
async def get_cast(id: int):
    cast = await db_manager.get_cast(id)
    if not cast:
        raise HTTPException(status_code=404, detail="Category not found")
    return cast

@categories.get('/', response_model=List[CategoryOut])
async def get_categories():
    return await db_manager.get_all_categories()