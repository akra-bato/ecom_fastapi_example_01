from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    # JWT Config
    secret_key: str
    algorithm: str
    access_token_expire_minutes: int
    refresh_token_expire_minutes: int

    class Config:
        env_file = ".env"


settings = Settings(
    secret_key='12345678',
    algorithm='HS256',
    access_token_expire_minutes=15,
    refresh_token_expire_minutes=10080)