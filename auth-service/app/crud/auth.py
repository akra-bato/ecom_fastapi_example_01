from fastapi import HTTPException, Depends, status
from fastapi.security.oauth2 import OAuth2PasswordBearer, OAuth2PasswordRequestForm
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.db.session import get_db
from shared.security import verify_password, get_user_token, get_token_payload, get_password_hash

from shared.responses import ResponseHandler
from app.schemas.auth import Signup
from app.models.models import User, Permission, Role, UserRole, RolePermission

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="token")


class AuthService:
    @staticmethod
    async def login(
        user_credentials: OAuth2PasswordRequestForm = Depends(), 
        db: AsyncSession = Depends(get_db)
    ):
        query = (
            select(User)
            .filter(User.username == user_credentials.username)
        )
        result = await db.execute(query)
        user = result.scalars().first()    
        if not user:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="Invalid Credentials"
            )

        if not verify_password(user_credentials.password, user.password):
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="Invalid Credentials"
            )

        query = (
            select(Permission.name)
            .join(RolePermission, Permission.id == RolePermission.permission_id)
            .join(UserRole, RolePermission.role_id == UserRole.role_id)
            .where(UserRole.user_id == user.id)
        )
        result = await db.execute(query)
        permissions = result.scalars().all()

        return await get_user_token(id=user.id, permissions=permissions)

    @staticmethod
    async def signup(db: AsyncSession, user: Signup):
        hashed_password = get_password_hash(user.password)
        user.password = hashed_password
        user = User(id=None, **user.model_dump())
        query = (
            select(Role)
            .filter(Role.name == "customer")
        )
        result = await db.execute(query)
        role = result.scalars().first()
        if not role:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="Correct role for user in database doesn't exists"
            )
        db.add(user)
        await db.commit()
        await db.refresh(user)
        user_role = UserRole(id=None, user_id=user.id, role_id=role.id)
        db.add(user_role)
        await db.commit()
        return ResponseHandler.create_success(user.username, user.id, user)

    @staticmethod
    async def get_refresh_token(token: str, db: AsyncSession):
        payload = get_token_payload(token)
        user_id = payload.get('id', None)
        if not user_id:
            raise ResponseHandler.invalid_token('refresh')
        query = (
            select(User)
            .filter(User.id == user_id)
        )
        result = await db.execute(query)
        user = result.scalars().first()        
        if not user:
            raise ResponseHandler.invalid_token('refresh')

        query = (
            select(Permission.name)
            .join(RolePermission, Permission.id == RolePermission.permission_id)
            .join(UserRole, RolePermission.role_id == UserRole.role_id)
            .where(UserRole.user_id == user.id)
        )
        result = await db.execute(query)
        permissions = result.scalars().all()

        return await get_user_token(id=user.id, permissions=permissions, refresh_token=token)
