from fastapi import APIRouter, Depends, Query, status
from sqlalchemy.orm import Session

from app.models.session import get_db
from app.schemas.categories import CategoryCreate, CategoryOut, CategoriesOut, CategoryOutDelete, CategoryUpdate
from app.crud.categories import CategoryService
#from app.core.security import check_admin_role

#from shared.utils import fetch_category_info

categories = APIRouter(prefix='/api/v1/catalog', tags=['categories'])

# Get All Categories
@categories.get(
        '/categories/', 
        response_description="Get All Categories",
        response_model=CategoriesOut,
        status_code=status.HTTP_200_OK)
async def get_all_categories(db: Session = Depends(get_db)):
    return CategoryService.get_all_categories(db)
    # query = Category.__table__.select()
    # return await database.fetch_all(query=query)

# Get Category By ID
@categories.get(
        '/categories/{id}/', 
        response_description="Get Category By ID",
        response_model=CategoryOut,
        status_code=status.HTTP_200_OK)
async def get_category(id: int, db: Session = Depends(get_db)):
    return CategoryService.get_category(db, id)
    # query = Category.__table__.select().where(Category.__table__.c.id == id)
    # product = await database.fetch_one(query=query)
    # if not product:
    #     raise HTTPException(status_code=404, detail="Category not found")
    # return product

# Create New Category
@categories.post(
        '/categories/', 
        response_description="Create New Category",
        response_model=CategoryOut, 
        status_code=status.HTTP_201_CREATED)
async def create_category(category: CategoryCreate, db: Session = Depends(get_db)):
    return CategoryService.create_category(db, category)
    # category_id = payload.category_id
    # try:
    #     category = await fetch_category_info(category_id)
    # except httpx.HTTPStatusError:
    #     raise HTTPException(status_code=404, detail=f"Category {category_id} not found")
    # query = Category.__table__.insert().values(**payload.dict())
    # product_id = await database.execute(query=query)
    # response = {
    #     'id': product_id,
    #     **payload.dict()
    # }
    # return response

# Update Existing Category By ID
@categories.put(
        '/categories/{id}/', 
        response_description="Update Existing Category By ID",
        response_model=CategoryOut, 
        status_code=status.HTTP_200_OK)
async def update_category(id: int, updated_category: CategoryUpdate, db: Session = Depends(get_db)):
    return CategoryService.update_category(db, id, updated_category)
    # query = Category.__table__.select().where(Category.__table__.c.id == id)
    # product = await database.fetch_one(query=query)
    # if not product:
    #     raise HTTPException(status_code=404, detail="Category not found")
    # category_id = payload.category_id
    # try:
    #     category = await fetch_category_info(category_id)
    # except httpx.HTTPStatusError:
    #     raise HTTPException(status_code=404, detail=f"Category {category_id} not found")
    # query = Category.__table__.update().where(Category.__table__.c.id == id).values(**payload.dict())
    # await database.execute(query=query) 
    # response = {
    #     'id': id,
    #     **payload.dict()
    # }
    # return response

# Delete Category By ID
@categories.delete(
        '/categories/{id}/', 
        response_description="Delete Category By ID",
        response_model=CategoryOutDelete, 
        status_code=status.HTTP_200_OK)
async def delete_category(id: int, db: Session = Depends(get_db)):
    return CategoryService.delete_category(db, id)
    # query = Category.__table__.select().where(Category.__table__.c.id == id)
    # product = await database.fetch_one(query=query)
    # if not product:
    #     raise HTTPException(status_code=404, detail="Category not found")
    # query = Category.__table__.delete().where(Category.__table__.c.id == id)
    # await database.execute(query=query)    
    # return None
