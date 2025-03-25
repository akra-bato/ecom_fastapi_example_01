import os

from sqlalchemy import (Column, MetaData, Table, 
                        ForeignKey, Integer, Float, String, DateTime,
                        create_engine, ARRAY)

from databases import Database

DATABASE_URL = os.getenv('DATABASE_URI')

engine = create_engine(DATABASE_URL)
metadata = MetaData()

orders = Table(
    'orders',
    metadata,
    Column('id', Integer, primary_key=True),
    Column('user_id', Integer),
    Column('status', String(20)),
    Column('total_price', Float),
    Column('created_at', DateTime),
    Column('updated_at', DateTime)
)

order_items = Table(
    'order_items',
    metadata,
    Column('id', Integer, primary_key=True),
    Column('orders_id', Integer, ForeignKey("orders.id", ondelete="CASCADE"), nullable=False),
    Column('product_id', Integer),
    Column('quantity', Integer),
    Column('price_at_moment', Float)
)

database = Database(DATABASE_URL)