from app.api.models import OrderIn, OrderOut, OrderUpdate, OrderItemIn, OrderItemOut, OrderItemUpdate
from app.api.db import Orders, Order_items, database

async def add_order(payload: OrderIn):
    query = Orders.__table__.insert().values(**payload.dict())
    return await database.execute(query=query)

async def get_order(id):
    query = Orders.__table__.select().where(Orders.__table__.c.id == id)
    return await database.fetch_one(query=query)

async def get_all_orders():
    query = Orders.__table__.select()
    return await database.fetch_all(query=query)

async def update_order(id, payload: OrderIn):
    query = Orders.__table__.update().where(Orders.__table__.c.id == id).values(**payload.dict())
    return await database.execute(query=query)      

async def delete_order(id):
    query = Orders.__table__.delete().where(Orders.__table__.c.id == id)
    return await database.execute(query=query)  

async def add_order_item(payload: OrderItemIn):
    query = Order_items.__table__.insert().values(**payload.dict())
    return await database.execute(query=query)

async def get_order_item(id):
    query = Order_items.__table__.select().where(Order_items.__table__.c.id == id)
    return await database.fetch_one(query=query)

async def get_all_order_items():
    query = Order_items.__table__.select()
    return await database.fetch_all(query=query)

async def update_order_item(id, payload: OrderItemIn):
    query = Order_items.__table__.update().where(Order_items.__table__.c.id == id).values(**payload.dict())
    return await database.execute(query=query)      

async def delete_order_item(id):
    query = Order_items.__table__.delete().where(Order_items.__table__.c.id == id)
    return await database.execute(query=query)  