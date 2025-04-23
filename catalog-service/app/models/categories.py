from sqlalchemy import (Column, ForeignKey, Enum,
                        Integer, Float, String, DateTime, ARRAY)
from sqlalchemy.orm import relationship

from app.db.session import Base


class Category(Base):
    __tablename__ = 'categories'
    __table_args__ = {'schema': 'catalog'}

    id = Column('id', Integer, primary_key=True, nullable=False)
    name = Column('name', String(50), nullable=False)

    # Relationship with products
    products = relationship("Product", back_populates="category", lazy="joined")

    def __str__(self):
        return f'ID : {self.id}\tName : {self.name}'