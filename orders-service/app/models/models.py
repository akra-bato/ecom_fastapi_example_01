#import os

from sqlalchemy import (create_engine, MetaData, Table, Column, 
                        ForeignKey, Integer, Float, String, DateTime, ARRAY)
from sqlalchemy.orm import relationship

from app.db.session import Base

class Order(Base):
    __tablename__ = 'orders'
    __table_args__ = {'schema': 'orders'}

    id = Column('id', Integer, primary_key=True)
    user_id = Column('user_id', Integer)
    status = Column('status', String(20))
    total_amount = Column('total_amount', Float)
    created_at = Column('created_at', DateTime)
    updated_at = Column('updated_at', DateTime)

    # Relationship with order item
    order_items = relationship("OrderItem", back_populates="order")

    def __str__(self):
        return f'ID : {self.id}\tUser ID : {self.user_id}\tStatus : {self.status}' \
               f'\tTotal price : {self.total_amount}' \
               f'\tUser ID : {self.user_id}\tStatus : {self.status}'  


class OrderItem(Base):
    __tablename__ = 'order_items'
    __table_args__ = {'schema': 'orders'}
    
    id = Column('id', Integer, primary_key=True)
    order_id = Column('order_id', Integer, ForeignKey("orders.orders.id", ondelete="CASCADE"), nullable=False)
    product_id = Column('product_id', Integer)
    quantity = Column('quantity', Integer)
    subtotal = Column('subtotal', Float)

    # Relationship with order
    order = relationship("Order", back_populates="order_items")    

    def __str__(self):
        return f'ID : {self.id}\tOrder ID : {self.order_id}\tProduct ID : {self.product_id}' \
               f'\tQuantity : {self.quantity}\tPrice at moment : {self.subtotal}'  


