from fastapi import FastAPI
from app.routes.auth import auth

app = FastAPI(openapi_url="/api/v1/auth/openapi.json", docs_url="/api/v1/auth/docs")

app.include_router(auth)