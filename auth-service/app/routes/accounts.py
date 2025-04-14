from fastapi.security.http import HTTPAuthorizationCredentials
from fastapi.security import HTTPBearer
from fastapi import APIRouter, Depends
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.db.session import get_db
from app.crud.accounts import AccountService
from app.schemas.accounts import AccountOut, AccountUpdate
from app.core.security import auth_scheme


account = APIRouter(tags=["Account"], prefix="/api/v1/auth")
auth_scheme = HTTPBearer()


@account.get("/", response_model=AccountOut)
async def get_my_info(
        db: AsyncSession = Depends(get_db),
        token: HTTPAuthorizationCredentials = Depends(auth_scheme)):
    return await AccountService.get_my_info(db, token)


@account.put("/", response_model=AccountOut)
async def edit_my_info(
        updated_user: AccountUpdate,
        db: AsyncSession = Depends(get_db),
        token: HTTPAuthorizationCredentials = Depends(auth_scheme)):
    return await AccountService.edit_my_info(db, token, updated_user)


@account.delete("/", response_model=AccountOut)
async def remove_my_account(
        db: AsyncSession = Depends(get_db),
        token: HTTPAuthorizationCredentials = Depends(auth_scheme)):
    return await AccountService.remove_my_account(db, token)
