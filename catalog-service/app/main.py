from fastapi import FastAPI
from app.api.categories import categories
from app.api.products import products
from app.api.db import database, engine, Base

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