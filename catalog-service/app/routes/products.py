from fastapi import APIRouter, Depends, Query, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.db.session import get_db
from app.schemas.products import ProductCreate, ProductOut, ProductsOut, ProductOutDelete, ProductUpdate
from app.crud.products import ProductsService
from shared.security import require_permission


products = APIRouter(prefix='/api/v1/catalog', tags=['products'])

# Get All Products
@products.get(
        '/products/', 
        summary="Get All Products",
        response_model=ProductsOut, 
        status_code=status.HTTP_200_OK,
        # dependencies = [Depends(require_permission("view_catalog"))]
)
async def get_products(
    db: AsyncSession = Depends(get_db),
    payload = Depends(require_permission("view_catalog")),
    page: int = Query(1, ge=1, description="Page number"),
    limit: int = Query(10, ge=1, le=100, description="Items per page"),
    search: str | None = Query("", description="Search based title of products"),
):
    return await ProductsService.get_all_products(db, page, limit, search)   

# Get Product By ID
@products.get(
        '/products/{id}/', 
        summary="Get Product By ID",
        response_model=ProductOut, 
        status_code=status.HTTP_200_OK,
        # dependencies=[Depends(require_permission("view_catalog"))]
)
async def get_product(
    id: int, 
    db: AsyncSession = Depends(get_db),
    payload=Depends(require_permission("view_catalog"))
):
    print("Trying to get product...")
    return await ProductsService.get_product(db, id)

# Create New Product
@products.post(
        '/products/', 
        summary="Create New Product",
        response_model=ProductOut, 
        response_model_exclude_unset=True,
        status_code=status.HTTP_201_CREATED,
        dependencies=[Depends(require_permission("create_product"))]
)
async def create_product(
    product: ProductCreate, 
    db: AsyncSession = Depends(get_db),
):
    return await ProductsService.create_product(db, product)

# Update Existing Product By ID
@products.put(
        '/products/{id}/', 
        summary="Update Existing Product By ID",
        response_model=ProductOut, 
        response_model_exclude_unset=True,
        status_code=status.HTTP_200_OK,
        dependencies = [Depends(require_permission("create_product"))]
)
async def update_product(
    id: int, 
    updated_product: ProductUpdate, 
    db: AsyncSession = Depends(get_db),
):
    return await ProductsService.update_product(db, id, updated_product)

# Delete Product By ID
@products.delete(
        '/products/{id}/', 
        summary="Delete Product By ID",
        response_model=ProductOutDelete, 
        status_code=status.HTTP_200_OK,
        dependencies=[Depends(require_permission("delete_product"))]
)
async def delete_product(
    id: int, 
    db: AsyncSession = Depends(get_db),
):
    return await ProductsService.delete_product(db, id)
