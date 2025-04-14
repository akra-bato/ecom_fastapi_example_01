from jose import JWTError, jwt

from .config import settings
from .responses import ResponseHandler


# Get Payload Of Token
def get_token_payload(token: str):
    try:
        return jwt.decode(token, settings.secret_key, [settings.algorithm])
    except JWTError:
        raise ResponseHandler.invalid_token('access')


def get_current_user(token: str):
    user = get_token_payload(token.credentials)
    return user.get('id')
    

