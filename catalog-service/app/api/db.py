import os

from sqlalchemy import (Column, MetaData, ForeignKey, Integer, Float, String, Table,
                        create_engine, ARRAY)

from databases import Database

DATABASE_URL = os.getenv('DATABASE_URI')

engine = create_engine(DATABASE_URL)
metadata = MetaData()

products = Table(
    'products',
    metadata,
    Column('id', Integer, primary_key=True),
    Column('name', String(50)),
    Column('price', Float),
    Column('category_id', Integer, ForeignKey("categories.id", ondelete="CASCADE"), nullable=False)
)

categories = Table(
    'categories',
    metadata,
    Column('id', Integer, primary_key=True),
    Column('name', String(50))    
)

database = Database(DATABASE_URL)