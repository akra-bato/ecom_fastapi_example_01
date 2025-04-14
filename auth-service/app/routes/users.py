from fastapi import APIRouter, Depends, Query, status
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.db.session import get_db
from app.schemas.users import UserCreate, UserOut, UsersOut, UserOutDelete, UserUpdate
from app.core.security import check_admin_role
from app.crud.users import UserService


users = APIRouter(tags=["Users"], prefix="/api/v1/auth")


# Get All Users
@users.get(
    "/users/",
    status_code=status.HTTP_200_OK,
    response_model=UsersOut,
    dependencies=[])
    # dependencies=[Depends(check_admin_role)])
async def get_all_users(
    db: AsyncSession = Depends(get_db),
    role: str = Query("user", enum=["user", "admin"])
):
    return await UserService.get_all_users(db, role)


# Get User By ID
@users.get(
    "/users/{user_id}/",
    status_code=status.HTTP_200_OK,
    response_model=UserOut,
    dependencies=[])
    # dependencies=[Depends(check_admin_role)])
async def get_user(
        user_id: int, 
        db: AsyncSession = Depends(get_db)):
    return await UserService.get_user(db, user_id)


# Create New User
@users.post(
    "/users/",
    status_code=status.HTTP_201_CREATED,
    response_model=UserOut,
    dependencies=[Depends(check_admin_role)])
async def create_user(
        user: UserCreate, 
        db: AsyncSession = Depends(get_db)):
    return await UserService.create_user(db, user)


# Update Existing User
@users.put(
    "/users/{user_id}/",
    status_code=status.HTTP_200_OK,
    response_model=UserOut,
    dependencies=[Depends(check_admin_role)])
async def update_user(
        user_id: int, 
        updated_user: UserUpdate, 
        db: AsyncSession = Depends(get_db)):
    return await UserService.update_user(db, user_id, updated_user)


# Delete User By ID
@users.delete(
    "/users/{user_id}/",
    status_code=status.HTTP_200_OK,
    response_model=UserOutDelete,
    dependencies=[Depends(check_admin_role)])
async def delete_user(
        user_id: int, 
        db: AsyncSession = Depends(get_db)):
    return await UserService.delete_user(db, user_id)
