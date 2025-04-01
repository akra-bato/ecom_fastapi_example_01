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

class Orders(Base):
    __tablename__ = 'orders'
    id = Column('id', Integer, primary_key=True)
    user_id = Column('user_id', Integer, ForeignKey("users.id", ondelete="CASCADE"), nullable=False)
    status = Column('status', String(20))
    total_price = Column('total_price', Float)
    created_at = Column('created_at', DateTime)
    updated_at = Column('updated_at', DateTime)

    def __str__(self):
        return f'ID : {self.id}\tUser ID : {self.user_id}\tStatus : {self.status}\tTotal price : {self.total_price}' \
               f'\tUser ID : {self.user_id}\tStatus : {self.status}'  
    
class Order_items(Base):
    __tablename__ = 'order_items'
    id = Column('id', Integer, primary_key=True)
    order_id = Column('order_id', Integer, ForeignKey("orders.id", ondelete="CASCADE"), nullable=False)
    product_id = Column('product_id', Integer)
    quantity = Column('quantity', Integer)
    price_at_moment = Column('price_at_moment', Float)

    def __str__(self):
        return f'ID : {self.id}\tOrder ID : {self.order_id}\Product ID : {self.product_id}' \
               f'\tQuantity : {self.quantity}\tPrice at moment : {self.price_at_moment}'  

database = Database(DATABASE_URL)