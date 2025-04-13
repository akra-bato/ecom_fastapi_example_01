from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.models import User
from app.schemas.users import UserCreate, UserUpdate
from app.utils.responses import ResponseHandler
from app.core.security import get_password_hash


class UserService:
    @staticmethod
    async def get_all_users(db: AsyncSession, role: str = "user"):
        query = (
            select(User)
            .filter(User.role == role)
            .order_by(User.id.asc())
        )
        result = await db.execute(query)
        users = result.unique().scalars().all()   
        message = f"Page with users"
        return ResponseHandler.success(message, users)

    @staticmethod
    async def get_user(db: AsyncSession, user_id: int):
        query = (
            select(User)
            .filter(User.id == user_id)
        )
        result = await db.execute(query)
        user = result.scalars().first()
        if not user:
            ResponseHandler.not_found_error("User", user_id)
        return ResponseHandler.get_single_success(user.username, user_id, user)

    @staticmethod
    async def create_user(db: AsyncSession, user: UserCreate):
        hashed_password = get_password_hash(user.password)
        user.password = hashed_password
        user = User(id=None, **user.model_dump())
        db.add(user)
        await db.commit()
        await db.refresh(user)
        return ResponseHandler.create_success(user.username, user.id, user)

#        print(f"User: {user.model_dump()}")        

    @staticmethod
    async def update_user(db: AsyncSession, user_id: int, updated_user: UserUpdate):
        try:
            query = (
                select(User)
                .filter(User.id == user_id)
            )
            result = await db.execute(query)
            user = result.scalars().first()
        except httpx.HTTPStatusError:
            ResponseHandler.not_found_error("User", user_id) 
        
        print(f"User: {user.id}")
        for key, value in updated_user.model_dump().items():
            print(f"Key: {key}, Value: {value}")
            setattr(user, key, value)

        await db.commit()
        await db.refresh(user)
        return ResponseHandler.update_success(user.username, user.id, user)

    @staticmethod
    async def delete_user(db: AsyncSession, user_id: int):
        try:
            query = (
                select(User)
                .filter(User.id == user_id)
            )
            result = await db.execute(query)
            user = result.scalars().first()
        except httpx.HTTPStatusError:
            ResponseHandler.not_found_error("User", user_id)  
        
        await db.delete(user)
        await db.commit()
        return ResponseHandler.delete_success(user.username, user.id, user)
