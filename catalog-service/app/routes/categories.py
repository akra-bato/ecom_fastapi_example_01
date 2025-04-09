from fastapi import APIRouter, Depends, status
#from sqlalchemy.orm import Session
from sqlalchemy.ext.asyncio import AsyncSession

from app.db.session import get_db
from app.schemas.categories import CategoryCreate, CategoryOut, CategoriesOut, CategoryOutDelete, CategoryUpdate
from app.crud.categories import CategoryService
#from app.core.security import check_admin_role

categories = APIRouter(prefix='/api/v1/catalog', tags=['categories'])

# Get All Categories
@categories.get(
        '/categories/', 
        summary="Get All Categories",
        response_model=CategoriesOut,
        status_code=status.HTTP_200_OK)
async def get_all_categories(db: AsyncSession = Depends(get_db)):
    return await CategoryService.get_all_categories(db)

# Get Category By ID
@categories.get(
        '/categories/{id}/', 
        summary="Get Category By ID",
        response_model=CategoryOut,
        status_code=status.HTTP_200_OK)
async def get_category(id: int, db: AsyncSession = Depends(get_db)):
    return await CategoryService.get_category(db, id)

# Create New Category
@categories.post(
        '/categories/', 
        summary="Create New Category",
        response_model=CategoryOut, 
        status_code=status.HTTP_201_CREATED)
async def create_category(category: CategoryCreate, db: AsyncSession = Depends(get_db)):
    return await CategoryService.create_category(db, category)

# Update Existing Category By ID
@categories.put(
        '/categories/{id}/', 
        summary="Update Existing Category By ID",
        response_model=CategoryOut, 
        status_code=status.HTTP_200_OK)
async def update_category(id: int, updated_category: CategoryUpdate, db: AsyncSession = Depends(get_db)):
    return await CategoryService.update_category(db, id, updated_category)

# Delete Category By ID
@categories.delete(
        '/categories/{id}/', 
        summary="Delete Category By ID",
        response_model=CategoryOutDelete, 
        status_code=status.HTTP_200_OK)
async def delete_category(id: int, db: AsyncSession = Depends(get_db)):
    return await CategoryService.delete_category(db, id)
