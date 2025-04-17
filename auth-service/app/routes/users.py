from fastapi.security.http import HTTPAuthorizationCredentials
from fastapi.security import HTTPBearer
from fastapi import APIRouter, Depends, Query, status
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.db.session import get_db
from app.schemas.users import UserCreate, UserOut, UsersOut, UserOutDelete, UserUpdate
from app.crud.users import UserService


users = APIRouter(tags=["Users"], prefix="/api/v1/auth")

auth_scheme = HTTPBearer()


# Get All Users
@users.get(
    "/users/",
    status_code=status.HTTP_200_OK,
    response_model=UsersOut,
)
async def get_all_users(
        db: AsyncSession = Depends(get_db),
        token: HTTPAuthorizationCredentials = Depends(auth_scheme),
        page: int = Query(1, ge=1, description="Page number"),
        limit: int = Query(10, ge=1, le=100, description="Items per page"),
        search: str | None = Query("", description="Search based username"),
        role: str = Query("user", enum=["user", "admin"]),
):
    return await UserService.get_all_users(db, page, limit, search, role)


# Get User By ID
@users.get(
    "/users/{user_id}/",
    status_code=status.HTTP_200_OK,
    response_model=UserOut,
)
async def get_user(
        user_id: int, 
        db: AsyncSession = Depends(get_db),
        token: HTTPAuthorizationCredentials = Depends(auth_scheme)
):
    return await UserService.get_user(db, user_id)


# Create New User
@users.post(
    "/users/",
    status_code=status.HTTP_201_CREATED,
    response_model=UserOut,
    response_model_exclude_unset=True,
)
async def create_user(
        user: UserCreate, 
        db: AsyncSession = Depends(get_db),
        token: HTTPAuthorizationCredentials = Depends(auth_scheme)
):
    return await UserService.create_user(db, user)


# Update Existing User
@users.put(
    "/users/{user_id}/",
    status_code=status.HTTP_200_OK,
    response_model=UserOut,
    response_model_exclude_unset=True,
)
async def update_user(
        user_id: int, 
        updated_user: UserUpdate, 
        db: AsyncSession = Depends(get_db),
        token: HTTPAuthorizationCredentials = Depends(auth_scheme)
):
    return await UserService.update_user(db, user_id, updated_user)


# Delete User By ID
@users.delete(
    "/users/{user_id}/",
    status_code=status.HTTP_200_OK,
    response_model=UserOutDelete,
)
async def delete_user(
        user_id: int, 
        db: AsyncSession = Depends(get_db),
        token: HTTPAuthorizationCredentials = Depends(auth_scheme)
):
    return await UserService.delete_user(db, user_id)
