from app.api.models import OrderIn, OrderOut, OrderUpdate, OrderItemIn, OrderItemOut, OrderItemUpdate
from app.api.db import orders, order_items, database

async def add_order(payload: OrderIn):
    query = orders.insert().values(**payload.dict())
    return await database.execute(query=query)

async def get_order(id):
    query = orders.select().where(orders.c.id == id)
    return await database.fetch_one(query=query)

async def get_all_orders():
    query = orders.select()
    return await database.fetch_all(query=query)

async def add_order_items(payload: OrderItemIn):
    query = order_items.insert().values(**payload.dict())
    return await database.execute(query=query)

async def get_order_items(id):
    query = order_items.select().where(order_items.c.id == id)
    return await database.fetch_one(query=query)

async def get_all_order_items():
    query = order_items.select()
    return await database.fetch_all(query=query)