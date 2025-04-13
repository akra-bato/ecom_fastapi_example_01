from fastapi import FastAPI
from app.routes.orders import orders
#from app.routes.order_items import order_items


app = FastAPI(openapi_url="/api/v1/orders/openapi.json", docs_url="/api/v1/orders/docs")

app.include_router(orders)
#app.include_router(order_items)
