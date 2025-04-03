import os

from sqlalchemy import (create_engine, MetaData, Table, Column, 
                        ForeignKey, Integer, Float, String, DateTime, ARRAY)
from sqlalchemy.ext.declarative import declarative_base

from databases import Database

DATABASE_URL = os.getenv('DATABASE_URI')

engine = create_engine(DATABASE_URL)

class Base:
    __allow_unmapped__ = True

Base = declarative_base(cls=Base)

class Products(Base):
    __tablename__ = 'products'
    id = Column('id', Integer, primary_key=True)
    name = Column('name', String(50))
    price = Column('price', Float)
    category_id = Column('category_id', Integer, ForeignKey("categories.id", ondelete="CASCADE"), nullable=False)

    def __str__(self):
        return f'ID : {self.id}\tName : {self.name}\tPrice : {self.price}\tCategory ID : {self.category_id}'

class Categories(Base):
    __tablename__ = 'categories'
    id = Column('id', Integer, primary_key=True)
    name = Column('name', String(50))

    def __str__(self):
        return f'ID : {self.id}\tName : {self.name}'

database = Database(DATABASE_URL)

Base.metadata.create_all(engine)