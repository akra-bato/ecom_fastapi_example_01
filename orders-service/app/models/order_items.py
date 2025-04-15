from sqlalchemy import (Column, ForeignKey, Enum,
                        Integer, Float, String, DateTime, ARRAY)
from sqlalchemy.sql.expression import text
from sqlalchemy.sql.sqltypes import TIMESTAMP
from sqlalchemy.orm import relationship

from app.db.session import Base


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
               f'\Price at time : {self.price_at_time}\tQuantity : {self.quantity}\tSubtotal : {self.subtotal}'  


