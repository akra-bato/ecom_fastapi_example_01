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



