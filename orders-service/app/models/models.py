from sqlalchemy import (Column, ForeignKey, Enum,
                        Integer, Float, String, DateTime, ARRAY)
from sqlalchemy.sql.expression import text
from sqlalchemy.sql.sqltypes import TIMESTAMP
from sqlalchemy.orm import relationship

from app.db.session import Base

class Order(Base):
    __tablename__ = 'orders'
    __table_args__ = {'schema': 'orders'}

    id = Column('id', Integer, primary_key=True, nullable=False)
    user_id = Column('user_id', Integer, nullable=False)
    status = Column('status', String(20), nullable=False)
    total_sum = Column('total_sum', Float, nullable=False)
    created_at = Column('created_at', TIMESTAMP(timezone=True), server_default=text("NOW()"), nullable=False)
    updated_at = Column('updated_at', TIMESTAMP(timezone=True), server_default=text("NOW()"), nullable=True)

    # Relationship with order item
    order_items = relationship("OrderItem", back_populates="order", lazy="joined")

    def __str__(self):
        return f'ID : {self.id}\tUser ID : {self.user_id}\tStatus : {self.status}' \
               f'\tTotal price : {self.total_sum}' \
               f'\tUser ID : {self.user_id}\tStatus : {self.status}'  


class OrderItem(Base):
    __tablename__ = 'order_items'
    __table_args__ = {'schema': 'orders'}
    
    id = Column('id', Integer, primary_key=True, nullable=False)
    order_id = Column('order_id', Integer, ForeignKey("orders.orders.id", ondelete="CASCADE"), nullable=False)
    product_id = Column('product_id', Integer, nullable=False)
    price_at_time = Column('price_at_time', Float, nullable=False)
    quantity = Column('quantity', Integer, nullable=False)
    subtotal = Column('subtotal', Float, nullable=False)

    # Relationship with order
    order = relationship("Order", back_populates="order_items", lazy="joined")    

    def __str__(self):
        return f'ID : {self.id}\tOrder ID : {self.order_id}\tProduct ID : {self.product_id}' \
               f'\tQuantity : {self.quantity}\tPrice at moment : {self.subtotal}'  


