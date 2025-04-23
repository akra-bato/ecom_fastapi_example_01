from pydantic import BaseModel, EmailStr
from datetime import datetime


class AccountBase(BaseModel):
    id: int
    username: str
    email: EmailStr
    role: str
    is_active: bool
    created_at: datetime
    # carts: List[OrderBase]

    class Config:
        from_attributes = True


class AccountUpdate(BaseModel):
    username: str
    email: EmailStr


class AccountOut(BaseModel):
    message: str
    data: AccountBase

    class Config:
        from_attributes = True
