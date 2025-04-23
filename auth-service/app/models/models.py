from datetime import datetime

from sqlalchemy import (Column, ForeignKey, Enum, Boolean,
                        Integer, Float, String, DateTime, ARRAY)
from sqlalchemy.sql.sqltypes import TIMESTAMP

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

    def __str__(self):
        return f'ID : {self.id}\tUser name : {self.username}' \
            f'\tEmail : {self.email}\tIs active: {self.is_active}' \
            f'\tCreated at : {self.created_at}\tUpdated at : {self.updated_at}'


class Role(Base):
    __tablename__ = 'roles'
    __table_args__ = {'schema': 'auth'}

    id = Column('id', Integer, primary_key=True, nullable=False)
    name = Column(String, unique=True, nullable=False)

    def __str__(self):
        return f'ID : {self.id}\tName : {self.name}'


class UserRole(Base):
    __tablename__ = 'user_roles'
    __table_args__ = {'schema': 'auth'}

    id = Column('id', Integer, primary_key=True, nullable=False)
    user_id = Column(
        'user_id', Integer,
        ForeignKey('auth.users.id', ondelete="CASCADE"),
        nullable=False
    )
    role_id = Column(
        'role_id', Integer,
        ForeignKey('auth.roles.id', ondelete="CASCADE"),
        nullable=False
    )

    def __str__(self):
        return f'ID: {self.id}\tUser ID: {self.user_id}\tRole ID: {self.role_id}'


class Permission(Base):
    __tablename__ = 'permissions'
    __table_args__ = {'schema': 'auth'}

    id = Column('id', Integer, primary_key=True, nullable=False)
    name = Column(String, unique=True, nullable=False)

    def __str__(self):
        return f'ID : {self.id}\tName : {self.name}'


class RolePermission(Base):
    __tablename__ = 'role_permissions'
    __table_args__ = {'schema': 'auth'}

    id = Column('id', Integer, primary_key=True, nullable=False)
    role_id = Column(
        'role_id', Integer,
        ForeignKey('auth.roles.id', ondelete="CASCADE"),
        nullable=False
    )
    permission_id = Column(
        'permission_id', Integer,
        ForeignKey('auth.permissions.id', ondelete="CASCADE"),
        nullable=False
    )

    def __str__(self):
        return f'ID : {self.id}\tRole ID: {self.role_id}\tPermission ID: {self.permission_id}'