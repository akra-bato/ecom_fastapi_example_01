from sqlalchemy.orm import Session

from app.models.models import User
from app.utils.responses import ResponseHandler
from app.core.security import get_password_hash, get_token_payload


class AccountService:
    @staticmethod
    def get_my_info(db: Session, token):
        user_id = get_token_payload(token.credentials).get('id')
        user = db.query(User).filter(User.id == user_id).first()  
        if user is None:
            ResponseHandler.not_found_error("User", user_id)
        return ResponseHandler.get_single_success(user.username, user.id, user)

    @staticmethod
    def edit_my_info(db: Session, token, updated_user):
        user_id = get_token_payload(token.credentials).get('id')
        user = db.query(User).filter(User.id == user_id).first() 
        if user is None:
            ResponseHandler.not_found_error("User", user_id)

        for key, value in updated_user.model_dump().items():
            setattr(user, key, value)

        db.commit()
        db.refresh(user)
        return ResponseHandler.update_success(user.username, user.id, user)

    @staticmethod
    def remove_my_account(db: Session, token):
        user_id = get_token_payload(token.credentials).get('id')
        user = db.query(User).filter(User.id == user_id).first() 
        if user is None:
            ResponseHandler.not_found_error("User", user_id)
        db.delete(user)
        db.commit()
        return ResponseHandler.delete_success(user.username, user.id, user)
