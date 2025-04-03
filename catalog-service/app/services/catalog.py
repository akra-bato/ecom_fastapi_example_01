from app.schemas.categories import CategoryIn, CategoryOut, CategoryUpdate
from app.schemas.products import ProductIn, ProductOut, ProductUpdate
from app.models.db import Products, Categories, database

async def add_product(payload: ProductIn):
    query = Products.__table__.insert().values(**payload.dict())
    return await database.execute(query=query)

async def get_product(id):
    query = Products.__table__.select().where(Products.__table__.c.id == id)
    return await database.fetch_one(query=query)

async def get_all_products():
    query = Products.__table__.select()
    return await database.fetch_all(query=query)

async def update_product(id, payload: ProductIn):
    query = Products.__table__.update().where(Products.__table__.c.id == id).values(**payload.dict())
    return await database.execute(query=query)      

async def delete_product(id):
    query = Products.__table__.delete().where(Products.__table__.c.id == id)
    return await database.execute(query=query)  

async def add_category(payload: CategoryIn):
    query = Categories.__table__.insert().values(**payload.dict())
    return await database.execute(query=query)

async def get_category(id):
    query = Categories.__table__.select().where(Categories.__table__.c.id == id)
    return await database.fetch_one(query=query)

async def get_all_categories():
    query = Categories.__table__.select()
    return await database.fetch_all(query=query)

async def update_category(id, payload: CategoryIn):
    query = Categories.__table__.update().where(Categories.__table__.c.id == id).values(**payload.dict())
    return await database.execute(query=query)      

async def delete_category(id):
    query = Categories.__table__.delete().where(Categories.__table__.c.id == id)
    return await database.execute(query=query)  