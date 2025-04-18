from fastapi.security import HTTPBearer

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from fastapi import HTTPException, Depends
from fastapi.security.http import HTTPAuthorizationCredentials

from app.db.session import get_db
from shared.responses import ResponseHandler
from app.models.models import User


auth_scheme = HTTPBearer()

async def check_admin_role(
        token: HTTPAuthorizationCredentials = Depends(auth_scheme),
        db: AsyncSession = Depends(get_db)):
    user = get_token_payload(token.credentials)
    user_id = user.get('id')
    query = (
        select(User)
        .filter(User.id == user_id)
    )
    result = await db.execute(query)
    user = result.scalars().first()
    if user is None:
        ResponseHandler.not_found_error("User", user_id) 
    if user.role != "admin":
        raise HTTPException(status_code=403, detail="Admin role required")
