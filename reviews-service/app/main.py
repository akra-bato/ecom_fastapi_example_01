from fastapi import FastAPI

app = FastAPI(openapi_url="/api/v1/reiviews/openapi.json", docs_url="/api/v1/reiviews/docs")
