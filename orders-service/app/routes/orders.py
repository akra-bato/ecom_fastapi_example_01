from fastapi.security import HTTPBearer
from fastapi.security.http import HTTPAuthorizationCredentials
from fastapi import APIRouter, Depends, Query, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.db.session import get_db
from app.schemas.orders import OrderCreate, OrderOut, OrdersOut, OrderOutDelete, OrderUpdate
from app.crud.orders import OrdersService
from shared.security import require_permission


auth_scheme = HTTPBearer()

orders = APIRouter(prefix='/api/v1/orders', tags=['orders'])

# Get All Orders
@orders.get(
        '/orders/', 
        summary="Get All Orders",
        response_model=OrdersOut, 
        status_code=status.HTTP_200_OK,
        dependencies=[Depends(require_permission("view_orders"))]
)
async def get_orders(
        db: AsyncSession = Depends(get_db),
        page: int = Query(1, ge=1, description="Page number"),
        limit: int = Query(10, ge=1, le=100, description="Items per page"),
        token: HTTPAuthorizationCredentials = Depends(auth_scheme)
):
    return await OrdersService.get_all_orders(token, db, page, limit)   

# Get Order By ID
@orders.get(
        '/orders/{id}/', 
        summary="Get Order By ID",
        response_model=OrderOut, 
        status_code=status.HTTP_200_OK,
        dependencies=[Depends(require_permission("view_orders"))]
)
async def get_order(
        id: int, 
        db: AsyncSession = Depends(get_db),
        token: HTTPAuthorizationCredentials = Depends(auth_scheme)
):
    return await OrdersService.get_order(token, db, id)

# Create New Order
@orders.post(
        '/orders/', 
        summary="Create New Order",
        response_model=OrderOut, 
        response_model_exclude_unset=True,
        status_code=status.HTTP_201_CREATED,
        dependencies=[Depends(require_permission("create_order"))]
)        
async def create_order(
        order: OrderCreate, 
        db: AsyncSession = Depends(get_db),
        token: HTTPAuthorizationCredentials = Depends(auth_scheme)
):
    return await OrdersService.create_order(token, db, order)

# Update Existing Order By ID
@orders.put(
        '/orders/{id}/', 
        summary="Update Existing Order By ID",
        response_model=OrderOut, 
        response_model_exclude_unset=True,
        status_code=status.HTTP_200_OK,
        dependencies=[Depends(require_permission("update_order_status"))]
)        
async def update_order(
        id: int, 
        updated_order: OrderUpdate, 
        db: AsyncSession = Depends(get_db),
        token: HTTPAuthorizationCredentials = Depends(auth_scheme)
):
    return await OrdersService.update_order(token, db, id, updated_order)

# Delete Order By ID
@orders.delete(
        '/orders/{id}/', 
        summary="Delete Order By ID",
        response_model=OrderOutDelete, 
        status_code=status.HTTP_200_OK,
        dependencies=[Depends(require_permission("delete_order"))]
)
async def delete_order(
        id: int, 
        db: AsyncSession = Depends(get_db),
        token: HTTPAuthorizationCredentials = Depends(auth_scheme)
):
    return await OrdersService.delete_order(token, db, id)
