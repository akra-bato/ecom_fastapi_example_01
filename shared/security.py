from datetime import datetime, timedelta
from pydantic import BaseModel

from fastapi import HTTPException, Depends, status
from fastapi.security.http import HTTPAuthorizationCredentials
from fastapi.security import HTTPBearer

from passlib.context import CryptContext
from jose import JWTError, jwt

from .config import settings
from .responses import ResponseHandler


auth_scheme = HTTPBearer()

# Get Payload Of Token
def get_token_payload(token: HTTPAuthorizationCredentials = Depends(auth_scheme)):
    try:
        payload = jwt.decode(token.credentials, settings.secret_key, [settings.algorithm])
        return payload
    except JWTError:
        raise ResponseHandler.invalid_token('access')


def get_current_user(token: HTTPAuthorizationCredentials = Depends(auth_scheme)):
    user = get_token_payload(token)
    return user.get('id')


def get_current_user_permissions(token: HTTPAuthorizationCredentials = Depends(auth_scheme)):
    user = get_token_payload(token)
    return user.get('permissions')


def require_permission(permission: str):
    def checker(payload = Depends(get_token_payload)):
        if permission not in payload["permissions"]:
            raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="Permission denied")
        return payload
    return checker


pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")


# Create Hash Password
def get_password_hash(password):
    return pwd_context.hash(password)


# Verify Hash Password
def verify_password(plain_password, hashed_password):
    return pwd_context.verify(plain_password, hashed_password)


# Create Access & Refresh Token
async def get_user_token(id: int, permissions = [], refresh_token=None):

    class TokenResponse(BaseModel):
        access_token: str
        refresh_token: str
        token_type: str = 'Bearer'
        expires_in: int
    
    payload = {"id": id, "permissions": permissions}

    access_token_expiry = timedelta(minutes=settings.access_token_expire_minutes)

    access_token = await create_access_token(payload, access_token_expiry)

    refresh_token_expiry = timedelta(minutes=settings.refresh_token_expire_minutes)
    if not refresh_token:
        refresh_token = await create_refresh_token(payload, refresh_token_expiry)

    return TokenResponse(
        access_token=access_token,
        refresh_token=refresh_token,
        expires_in=access_token_expiry.seconds
    )


# Create Access Token
async def create_access_token(data: dict, access_token_expiry=None):
    payload = data.copy()

    expire = datetime.utcnow() + timedelta(minutes=settings.access_token_expire_minutes)
    payload.update({"exp": expire})

    return jwt.encode(payload, settings.secret_key, algorithm=settings.algorithm)


# Create Refresh Token
async def create_refresh_token(data: dict, refresh_token_expiry=None):
    payload = data.copy()

    expire = datetime.utcnow() + timedelta(minutes=settings.refresh_token_expire_minutes)
    payload.update({"exp": expire})

    return jwt.encode(payload, settings.secret_key, algorithm=settings.algorithm)


