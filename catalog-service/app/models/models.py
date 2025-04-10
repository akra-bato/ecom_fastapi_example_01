from sqlalchemy import (create_engine, MetaData, Table, Column, 
                        ForeignKey, Integer, Float, String, DateTime, ARRAY)
from sqlalchemy.orm import relationship

from app.db.session import Base

class Product(Base):
    __tablename__ = 'products'
    __table_args__ = {'schema': 'catalog'}

    id = Column('id', Integer, primary_key=True, nullable=False)
    name = Column('name', String(50), nullable=False)
    price = Column('price', Float, nullable=False)
    description = Column('description', String(200), nullable=True)

    # Relationship with category
    category_id = Column('category_id', Integer, ForeignKey("catalog.categories.id", ondelete="CASCADE"), nullable=False)
    category = relationship("Category", back_populates="products", lazy="joined")

    def __str__(self):
        return f'ID : {self.id}\tName : {self.name}\tPrice : {self.price}\tCategory ID : {self.category_id}'


class Category(Base):
    __tablename__ = 'categories'
    __table_args__ = {'schema': 'catalog'}

    id = Column('id', Integer, primary_key=True, nullable=False)
    name = Column('name', String(50), nullable=False)

    # Relationship with products
    products = relationship("Product", back_populates="category", lazy="joined")

    def __str__(self):
        return f'ID : {self.id}\tName : {self.name}'
