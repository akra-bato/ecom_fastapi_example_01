from pydantic import BaseModel, EmailStr
from datetime import datetime
from typing import List, Optional


# Base
class BaseConfig:
    from_attributes = True


class UserBase(BaseModel):
    id: int
    username: str
    email: EmailStr
    password: str
    is_active: bool
    created_at: Optional[datetime]
    updated_at: Optional[datetime]
    role: str

    class Config(BaseConfig):
        pass


class Signup(BaseModel):
    username: str
    email: str
    password: str

    class Config(BaseConfig):
        pass


class UserOut(BaseModel):
    message: str
    data: UserBase

    class Config(BaseConfig):
        pass



