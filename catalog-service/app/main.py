from fastapi import FastAPI
from app.crud.categories import categories
from app.crud.products import products
from app.models.db import database, engine, Base

Base.metadata.create_all(engine)

app = FastAPI(openapi_url="/api/v1/catalog/openapi.json", docs_url="/api/v1/catalog/docs")

@app.on_event("startup")
async def startup():
    await database.connect()

@app.on_event("shutdown")
async def shutdown():
    await database.disconnect()

app.include_router(categories, prefix='/api/v1/catalog', tags=['categories'])
app.include_router(products, prefix='/api/v1/catalog', tags=['products'])