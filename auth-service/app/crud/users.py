from sqlalchemy.orm import Session
import httpx

from app.models.models import User
from app.schemas.users import UserCreate, UserUpdate
from app.utils.responses import ResponseHandler
from app.core.security import get_password_hash


class UserService:
    @staticmethod
    def get_all_users(db: Session, role: str = "user"):
        users = db.query(User).order_by(User.id.asc()).filter(User.role == role).all()
        message = f"Page with users"
        return ResponseHandler.success(message, users)

    @staticmethod
    def get_user(db: Session, user_id: int):
        user = db.query(User).filter(User.id == user_id).first()
        if user is None:
            ResponseHandler.not_found_error("User", user_id)
        return ResponseHandler.get_single_success(user.username, user_id, user)

    @staticmethod
    def create_user(db: Session, user: UserCreate):
        hashed_password = get_password_hash(user.password)
        user.password = hashed_password
        user = User(id=None, **user.model_dump())
        db.add(user)
        db.commit()
        db.refresh(user)
        return ResponseHandler.create_success(user.username, user.id, user)

    @staticmethod
    def update_user(db: Session, user_id: int, updated_user: UserUpdate):
        user = db.query(User).filter(User.id == user_id).first()
        if user is None:
            ResponseHandler.not_found_error("User", user_id) 
        
        for key, value in updated_user.model_dump().items():
            setattr(user, key, value)

        db.commit()
        db.refresh(user)
        return ResponseHandler.update_success(user.username, user.id, user)

    @staticmethod
    def delete_user(db: Session, user_id: int):
        user = db.query(User).filter(User.id == user_id).first()
        if user is None:
            ResponseHandler.not_found_error("User", user_id)
        print("Delete user: ", user)
        db.delete(user)
        db.commit()
        return ResponseHandler.delete_success(user.username, user.id, user)
