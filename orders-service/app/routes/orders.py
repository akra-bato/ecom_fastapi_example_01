from fastapi import APIRouter, Depends, Query, status
#from sqlalchemy.orm import Session
from sqlalchemy.ext.asyncio import AsyncSession

from app.db.session import get_db

from app.schemas.orders import OrderCreate, OrderOut, OrdersOut, OrderOutDelete, OrderUpdate
from app.crud.orders import OrdersService

from app.models.models import Order
#from app.core.security import check_admin_role
from shared.utils import fetch_category_info

orders = APIRouter(prefix='/api/v1/orders', tags=['orders'])

# Get All Orders
@orders.get(
        '/orders/', 
        summary="Get All Orders",
        response_model=OrdersOut, 
        status_code=status.HTTP_200_OK)
async def get_products(db: AsyncSession = Depends(get_db)):
    return await OrdersService.get_all_orders(db)   

# Get Order By ID
@orders.get(
        '/orders/{id}/', 
        summary="Get Order By ID",
        response_model=OrderOut, 
        status_code=status.HTTP_200_OK)
async def get_order(id: int, db: AsyncSession = Depends(get_db)):
    return await OrdersService.get_order(db, id)

# Create New Order
@orders.post(
        '/orders/', 
        summary="Create New Order",
        response_model=OrderOut, 
        status_code=status.HTTP_201_CREATED)
async def create_order(order: OrderCreate, db: AsyncSession = Depends(get_db)):
    return await OrdersService.create_order(db, order)

# Update Existing Order By ID
@orders.put(
        '/orders/{id}/', 
        summary="Update Existing Order By ID",
        response_model=OrderOut, 
        status_code=status.HTTP_200_OK)
async def update_order(id: int, updated_order: OrderUpdate, db: AsyncSession = Depends(get_db)):
    return await OrdersService.update_order(db, id, updated_order)

# Delete Order By ID
@orders.delete(
        '/orders/{id}/', 
        summary="Delete Order By ID",
        response_model=OrderOutDelete, 
        status_code=status.HTTP_200_OK)
async def delete_order(id: int, db: AsyncSession = Depends(get_db)):
    return await OrdersService.delete_order(db, id)
