from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.models import User
from app.utils.responses import ResponseHandler
from app.core.security import get_password_hash, get_token_payload


class AccountService:
    @staticmethod
    async def get_my_info(token: str, db: AsyncSession):
        user_id = get_token_payload(token.credentials).get('id')
        query = (
            select(User)
            .filter(User.id == user_id)
        )        
        result = await db.execute(query)
        user = result.scalars().first()
        if not user:
            ResponseHandler.not_found_error("User", user_id)
        return ResponseHandler.get_single_success(user.username, user.id, user)

    @staticmethod
    async def edit_my_info(token: str, db: AsyncSession, updated_user):
        user_id = get_token_payload(token.credentials).get('id')
        query = (
            select(User)
            .filter(User.id == user_id)
        )        
        result = await db.execute(query)
        user = result.scalars().first()
        if not user:
            ResponseHandler.not_found_error("User", user_id)

        for key, value in updated_user.model_dump().items():
            setattr(user, key, value)

        await db.commit()
        await db.refresh(user)
        return ResponseHandler.update_success(user.username, user.id, user)

    @staticmethod
    async def remove_my_account(token: str, db: AsyncSession):
        user_id = get_token_payload(token.credentials).get('id')
        query = (
            select(User)
            .filter(User.id == user_id)
        )        
        result = await db.execute(query)
        user = result.scalars().first()
        if not user:
            ResponseHandler.not_found_error("User", user_id)
        await db.delete(user)
        await db.commit()
        return ResponseHandler.delete_success(user.username, user.id, user)

