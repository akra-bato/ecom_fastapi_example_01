from fastapi import FastAPI
from app.routes.categories import categories
from app.routes.products import products

app = FastAPI(openapi_url="/api/v1/catalog/openapi.json", docs_url="/api/v1/catalog/docs")

app.include_router(categories)
app.include_router(products)