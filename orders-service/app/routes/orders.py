from fastapi import APIRouter, HTTPException
#from fastapi import Depends, Query
from typing import List
import httpx
#from sqlalchemy.orm import Session

from app.models.session import database
from app.models.db import Orders
#from app.models.session import get_db
from app.schemas.orders import OrderIn, OrderOut, OrderUpdate

from shared.utils import fetch_category_info

orders = APIRouter(prefix='/api/v1/orders', tags=['orders'])

# Get All Orders
@orders.get('/orders/', response_model=List[OrderOut])
async def get_orders():
    query = Orders.__table__.select()
    return await database.fetch_all(query=query)

# Get Order By ID
@orders.get('/orders/{id}/', response_model=OrderOut)
async def get_product(id: int):
    query = Orders.__table__.select().where(Orders.__table__.c.id == id)
    product = await database.fetch_one(query=query)
    if not product:
        raise HTTPException(status_code=404, detail="Order not found")
    return product

# Create New Order
@orders.post('/orders/', response_model=OrderOut, status_code=201)
async def create_product(payload: OrderIn):
    category_id = payload.category_id
    try:
        category = await fetch_category_info(category_id)
    except httpx.HTTPStatusError:
        raise HTTPException(status_code=404, detail=f"Category {category_id} not found")
    query = Orders.__table__.insert().values(**payload.dict())
    product_id = await database.execute(query=query)
    response = {
        'id': product_id,
        **payload.dict()
    }
    return response

# Update Existing Order By ID
@orders.put('/orders/{id}/', response_model=OrderOut, status_code=200)
async def update_product(id: int, payload: OrderIn):
    query = Orders.__table__.select().where(Orders.__table__.c.id == id)
    product = await database.fetch_one(query=query)
    if not product:
        raise HTTPException(status_code=404, detail="Order not found")
    category_id = payload.category_id
    try:
        category = await fetch_category_info(category_id)
    except httpx.HTTPStatusError:
        raise HTTPException(status_code=404, detail=f"Category {category_id} not found")
    query = Orders.__table__.update().where(Orders.__table__.c.id == id).values(**payload.dict())
    await database.execute(query=query) 
    response = {
        'id': id,
        **payload.dict()
    }
    return response

# Delete Order By ID
@orders.delete('/orders/{id}/', status_code=204)
async def delete_product(id: int):
    query = Orders.__table__.select().where(Orders.__table__.c.id == id)
    product = await database.fetch_one(query=query)
    if not product:
        raise HTTPException(status_code=404, detail="Order not found")
    query = Orders.__table__.delete().where(Orders.__table__.c.id == id)
    await database.execute(query=query)    
    return None