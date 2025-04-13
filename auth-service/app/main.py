from fastapi import FastAPI
from app.routes.auth import auth
from app.routes.accounts import account

app = FastAPI(openapi_url="/api/v1/auth/openapi.json", docs_url="/api/v1/auth/docs")

app.include_router(auth)
app.include_router(account)