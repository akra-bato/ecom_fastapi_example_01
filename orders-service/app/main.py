from fastapi import FastAPI
from app.routes.orders import orders


app = FastAPI(openapi_url="/api/v1/orders/openapi.json", docs_url="/api/v1/orders/docs")

app.include_router(orders)
#app.include_router(order_items)
