from fastapi import FastAPI
from app.crud.orders import orders
from app.crud.order_items import order_items
from app.models.db import database, engine, Base

Base.metadata.create_all(engine)

app = FastAPI(openapi_url="/api/v1/orders/openapi.json", docs_url="/api/v1/orders/docs")

@app.on_event("startup")
async def startup():
    await database.connect()

@app.on_event("shutdown")
async def shutdown():
    await database.disconnect()

app.include_router(orders, prefix='/api/v1/orders', tags=['orders'])
app.include_router(order_items, prefix='/api/v1/orders', tags=['order_items'])
