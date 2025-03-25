from fastapi import APIRouter, HTTPException
from typing import List

from app.api.models import ProductOut, ProductIn, ProductUpdate
from app.api import db_manager

products = APIRouter()

@products.post('/', response_model=ProductOut, status_code=201)
async def create_cast(payload: ProductIn):
    cast_id = await db_manager.add_cast(payload)

    response = {
        'id': cast_id,
        **payload.dict()
    }
    
    return response

@products.get('/{id}/', response_model=ProductOut)
async def get_cast(id: int):
    cast = await db_manager.get_cast(id)
    if not cast:
        raise HTTPException(status_code=404, detail="Product not found")
    return cast

@products.get('/', response_model=List[ProductOut])
async def get_products():
    return await db_manager.get_all_products()