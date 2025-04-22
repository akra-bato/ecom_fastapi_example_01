from fastapi import APIRouter, Depends, Query, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.db.session import get_db
from app.schemas.categories import CategoryCreate, CategoryOut, CategoriesOut, CategoryOutDelete, CategoryUpdate
from app.crud.categories import CategoryService
from shared.security import require_permission


categories = APIRouter(prefix='/api/v1/catalog', tags=['categories'])

# Get All Categories
@categories.get(
        '/categories/', 
        summary="Get All Categories",
        response_model=CategoriesOut,
        status_code=status.HTTP_200_OK,
        dependencies = [Depends(require_permission("view_catalog"))]
)
async def get_all_categories(
        db: AsyncSession = Depends(get_db),
        page: int = Query(1, ge=1, description="Page number"),
        limit: int = Query(10, ge=1, le=100, description="Items per page"),
        search: str | None = Query("", description="Search based name of categories"),       
):
    return await CategoryService.get_all_categories(db, page, limit, search)

# Get Category By ID
@categories.get(
        '/categories/{id}/', 
        summary="Get Category By ID",
        response_model=CategoryOut,
        status_code=status.HTTP_200_OK,
        dependencies=[Depends(require_permission("view_catalog"))]
)
async def get_category(
        id: int, 
        db: AsyncSession = Depends(get_db),
):
    return await CategoryService.get_category(db, id)

# Create New Category
@categories.post(
        '/categories/', 
        summary="Create New Category",
        response_model=CategoryOut, 
        response_model_exclude_unset=True,
        status_code=status.HTTP_201_CREATED,
        dependencies=[Depends(require_permission("create_category"))]
)
async def create_category(
        category: CategoryCreate, 
        db: AsyncSession = Depends(get_db),
):
    return await CategoryService.create_category(db, category)

# Update Existing Category By ID
@categories.put(
        '/categories/{id}/', 
        summary="Update Existing Category By ID",
        response_model=CategoryOut, 
        response_model_exclude_unset=True,
        status_code=status.HTTP_200_OK,
        dependencies=[Depends(require_permission("create_category"))]
)
async def update_category(
        id: int, updated_category: CategoryUpdate, 
        db: AsyncSession = Depends(get_db),
):
    return await CategoryService.update_category(db, id, updated_category)

# Delete Category By ID
@categories.delete(
        '/categories/{id}/', 
        summary="Delete Category By ID",
        response_model=CategoryOutDelete, 
        status_code=status.HTTP_200_OK,
        dependencies=[Depends(require_permission("delete_category"))]
)
async def delete_category(
        id: int, 
        db: AsyncSession = Depends(get_db),
):
    return await CategoryService.delete_category(db, id)
