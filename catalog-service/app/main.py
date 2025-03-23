from fastapi import FastAPI

app = FastAPI(openapi_url="/api/v1/catalog/openapi.json", docs_url="/api/v1/catalog/docs")
