from app.api.models import ProductIn, ProductOut, ProductUpdate, CategoryIn, CategoryOut, CategoryUpdate
from app.api.db import products, categories, database

async def add_product(payload: ProductIn):
    query = products.insert().values(**payload.dict())
    return await database.execute(query=query)

async def get_product(id):
    query = products.select().where(products.c.id == id)
    return await database.fetch_one(query=query)

async def get_all_products():
    query = products.select()
    return await database.fetch_all(query=query)

async def add_categories(payload: CategoryIn):
    query = categories.insert().values(**payload.dict())
    return await database.execute(query=query)

async def get_categories(id):
    query = categories.select().where(categories.c.id == id)
    return await database.fetch_one(query=query)

async def get_all_categories():
    query = categories.select()
    return await database.fetch_all(query=query)