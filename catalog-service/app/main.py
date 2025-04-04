from fastapi import FastAPI
from app.routes.categories import categories
from app.routes.products import products
from app.models.session import database

app = FastAPI(openapi_url="/api/v1/catalog/openapi.json", docs_url="/api/v1/catalog/docs")

@app.on_event("startup")
async def startup():
    await database.connect()

@app.on_event("shutdown")
async def shutdown():
    await database.disconnect()

app.include_router(categories)
app.include_router(products)