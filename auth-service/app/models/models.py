from datetime import datetime
from sqlalchemy import (Column, ForeignKey, Enum, Boolean,
                        Integer, Float, String, DateTime, ARRAY)
from sqlalchemy.sql.expression import text
from sqlalchemy.sql.sqltypes import TIMESTAMP
from sqlalchemy.orm import relationship

from app.db.session import Base

class User(Base):
    __tablename__ = 'users'
    __table_args__ = {'schema': 'auth'}    
    
    id = Column('id', Integer, primary_key=True, nullable=False)
    username = Column(String, nullable=False)
    email = Column('email', String, unique=True, nullable=False)
    password = Column(String, nullable=False)
    is_active = Column(Boolean, server_default="True", nullable=False)
    created_at = Column(TIMESTAMP(timezone=True), default=datetime.utcnow, nullable=False)
    updated_at = Column(TIMESTAMP(timezone=True), default=datetime.utcnow, nullable=False)    

    role = Column(Enum("admin", "user", name="user_roles"), nullable=False, server_default="user")
    