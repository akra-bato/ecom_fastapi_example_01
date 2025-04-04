from fastapi import APIRouter, Depends, Query, status
from sqlalchemy.orm import Session

from app.models.session import get_db
from app.schemas.products import ProductCreate, ProductOut, ProductsOut, ProductOutDelete, ProductUpdate
from app.crud.products import ProductsService
#from app.core.security import check_admin_role

products = APIRouter(prefix='/api/v1/catalog', tags=['products'])

# Get All Products
@products.get(
        '/products/', 
        response_description="Get All Products",
        response_model=ProductsOut, 
        status_code=status.HTTP_200_OK)
async def get_products(db: Session = Depends(get_db)):
    return ProductsService.get_all_products(db)   
#    query = Products.__table__.select()
#    return await database.fetch_all(query=query)

# Get Product By ID
@products.get(
        '/products/{id}/', 
        response_description="Get Product By ID",
        response_model=ProductOut, 
        status_code=status.HTTP_200_OK)
async def get_product(id: int, db: Session = Depends(get_db)):
    return ProductsService.get_product(db, id)
    # query = Products.__table__.select().where(Products.__table__.c.id == id)
    # product = await database.fetch_one(query=query)
    # if not product:
    #     raise HTTPException(status_code=404, detail="Product not found")
    # return product

# Create New Product
@products.post(
        '/products/', 
        response_description="Create New Product",
        response_model=ProductOut, 
        status_code=status.HTTP_201_CREATED)
async def create_product(product: ProductCreate, db: Session = Depends(get_db)):
    return ProductsService.create_product(db, product)
    category_id = payload.category_id
    try:
        category = await fetch_category_info(category_id)
    except httpx.HTTPStatusError:
        raise HTTPException(status_code=404, detail=f"Category {category_id} not found")
    query = Product.__table__.insert().values(**payload.dict())
    product_id = await database.execute(query=query)
    response = {
        'id': product_id,
        **payload.dict()
    }
    return response

# Update Existing Product By ID
@products.put(
        '/products/{id}/', 
        response_description="Update Existing Product By ID",
        response_model=ProductOut, 
        status_code=status.HTTP_200_OK)
async def update_product(id: int, updated_product: ProductUpdate, db: Session = Depends(get_db)):
    return ProductsService.update_product(db, id, updated_product)
    query = Product.__table__.select().where(Product.__table__.c.id == id)
    product = await database.fetch_one(query=query)
    if not product:
        raise HTTPException(status_code=404, detail="Product not found")
    category_id = payload.category_id
    try:
        category = await fetch_category_info(category_id)
    except httpx.HTTPStatusError:
        raise HTTPException(status_code=404, detail=f"Category {category_id} not found")
    query = Product.__table__.update().where(Product.__table__.c.id == id).values(**payload.dict())
    await database.execute(query=query) 
    response = {
        'id': id,
        **payload.dict()
    }
    return response

# Delete Product By ID
@products.delete(
        '/products/{id}/', 
        response_description="Delete Product By ID",
        response_model=ProductOutDelete, 
        status_code=status.HTTP_200_OK)
async def delete_product(id: int, db: Session = Depends(get_db)):
    return ProductsService.delete_product(db, id)
    query = Product.__table__.select().where(Product.__table__.c.id == id)
    product = await database.fetch_one(query=query)
    if not product:
        raise HTTPException(status_code=404, detail="Product not found")
    query = Product.__table__.delete().where(Product.__table__.c.id == id)
    await database.execute(query=query)    
    return None
