from fastapi import HTTPException, Depends, status
from fastapi.security.oauth2 import OAuth2PasswordBearer, OAuth2PasswordRequestForm
from sqlalchemy.orm import Session

from app.db.session import get_db
from app.core.security import verify_password, get_user_token, get_token_payload, get_password_hash

from app.utils.responses import ResponseHandler
from app.schemas.auth import Signup
from app.models.models import User

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="token")


class AuthService:
    @staticmethod
    async def login(
        user_credentials: OAuth2PasswordRequestForm = Depends(), 
        db: Session = Depends(get_db)
    ):
        user = db.query(User).filter(User.username == user_credentials.username).first()
        if not user:
            raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="Invalid Credentials")

        if not verify_password(user_credentials.password, user.password):
            raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="Invalid Credentials")

        return await get_user_token(id=user.id)

    @staticmethod
    async def signup(db: Session, user: Signup):
        hashed_password = get_password_hash(user.password)
        user.password = hashed_password
        # print(f"User: {user.model_dump()}") 
        user = User(id=None, **user.model_dump())
        db.add(user)
        db.commit()
        db.refresh(user)
        return ResponseHandler.create_success(user.username, user.id, user)

    @staticmethod
    async def get_refresh_token(token: str, db: Session):
        payload = get_token_payload(token)
        user_id = payload.get('id', None)
        if not user_id:
            raise ResponseHandler.invalid_token('refresh')
        
        user = db.query(User).filter(User.id == user_id).first()  
        if not user:
            raise ResponseHandler.invalid_token('refresh')

        return await get_user_token(id=user.id, refresh_token=token)
