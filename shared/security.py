from fastapi import HTTPException, Depends
from fastapi.security import HTTPBearer
from fastapi.security.http import HTTPAuthorizationCredentials
from sqlalchemy.ext.asyncio import AsyncSession


auth_scheme = HTTPBearer()

# Get Payload Of Token
def get_token_payload(token: str):
    try:
        return jwt.decode(token, settings.secret_key, [settings.algorithm])
    except JWTError:
        raise ResponseHandler.invalid_token('access')

# Get Current User
def get_current_user(token: str):
    user = get_token_payload(token.credentials)
    return user.get('id')

# Check if current user has Admin role
def check_admin_role(
        token: HTTPAuthorizationCredentials = Depends(auth_scheme),
        db: AsyncSession = Depends(get_db)):
    user = get_token_payload(token.credentials)
    user_id = user.get('id')
    role_user = db.query(User).filter(User.id == user_id).first()
    if role_user.role != "admin":
        raise HTTPException(status_code=403, detail="Admin role required")
