from fastapi import APIRouter, Depends, status, Header
#from sqlalchemy.orm import Session
from app.crud.auth import AuthService
from sqlalchemy.ext.asyncio import AsyncSession
from app.db.session import get_db
from fastapi.security.oauth2 import OAuth2PasswordRequestForm
from app.schemas.auth import UserOut, Signup


auth = APIRouter(tags=["Auth"], prefix="/api/v1/auth")


@auth.post("/signup/", status_code=status.HTTP_200_OK, response_model=UserOut)
async def user_signup(
        user: Signup,
        db: AsyncSession = Depends(get_db)):
    return await AuthService.signup(db, user)


@auth.post("/login/", status_code=status.HTTP_200_OK)
async def user_login(
        user_credentials: OAuth2PasswordRequestForm = Depends(),
        db: AsyncSession = Depends(get_db)):
    return await AuthService.login(user_credentials, db)


@auth.post("/refresh/", status_code=status.HTTP_200_OK)
async def refresh_access_token(
        refresh_token: str = Header(),
        db: AsyncSession = Depends(get_db)):
    return await AuthService.get_refresh_token(token=refresh_token, db=db)