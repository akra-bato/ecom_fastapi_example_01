import httpx, os

AUTH_SERVICE_URL = os.getenv('AUTH_SERVICE_URL')
CATALOG_SERVICE_URL = os.getenv('CATALOG_SERVICE_URL')
ORDERS_SERVICE_URL = os.getenv('ORDERS_SERVICE_URL')

async def fetch_user_info(user_id: int) -> dict:
    async with httpx.AsyncClient() as client:
        print("Auth URL: ", f"{AUTH_SERVICE_URL}/users/{user_id}/")
        response = await client.get(f"{AUTH_SERVICE_URL}/users/{user_id}/")
        response.raise_for_status()
        return response.json()

async def fetch_product_info(product_id: int) -> dict:
    async with httpx.AsyncClient() as client:
        print("Product URL: ", f"{CATALOG_SERVICE_URL}/products/{product_id}/")
        response = await client.get(f"{CATALOG_SERVICE_URL}/products/{product_id}/")
        response.raise_for_status()
        return response.json()

async def fetch_category_info(category_id: int) -> dict:
    async with httpx.AsyncClient() as client:
        print("Category URL: ", f"{CATALOG_SERVICE_URL}/categories/{category_id}/")
        response = await client.get(f"{CATALOG_SERVICE_URL}/categories/{category_id}/")
        response.raise_for_status()
        return response.json()
    
async def fetch_order_info(order_id: int) -> dict:
    async with httpx.AsyncClient() as client:
        response = await client.get(f"{ORDERS_SERVICE_URL}/orders/{order_id}/")
        response.raise_for_status()
        return response.json()