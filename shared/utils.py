import httpx, os

AUTH_SERVICE_URL = os.getenv('AUTH_SERVICE_URL')
CATALOG_SERVICE_URL = os.getenv('CATALOG_SERVICE_URL')
ORDERS_SERVICE_URL = os.getenv('ORDERS_SERVICE_URL')

async def fetch_user_info(token_credentials: str, user_id: int) -> dict:
    headers = {
        "Authorization": f"Bearer {token_credentials}"
    }
    async with httpx.AsyncClient() as client:
        response = await client.get(
            f"{AUTH_SERVICE_URL}/users/{user_id}/",
            headers=headers
        )
        response.raise_for_status()
        return response.json()

async def fetch_product_info(token_credentials: str, product_id: int) -> dict:
    headers = {
        "Authorization": f"Bearer {token_credentials}"
    }
    async with httpx.AsyncClient() as client:
        response = await client.get(
            f"{CATALOG_SERVICE_URL}/products/{product_id}/",
            headers=headers
        )
        response.raise_for_status()
        return response.json()

async def fetch_category_info(token_credentials: str, category_id: int) -> dict:
    headers = {
        "Authorization": f"Bearer {token_credentials}"
    }
    async with httpx.AsyncClient() as client:
        response = await client.get(
            f"{CATALOG_SERVICE_URL}/categories/{category_id}/",
            headers=headers
        )
        response.raise_for_status()
        return response.json()
    
async def fetch_order_info(token_credentials: str, order_id: int) -> dict:
    headers = {
        "Authorization": f"Bearer {token_credentials}"
    }
    async with httpx.AsyncClient() as client:
        response = await client.get(
            f"{ORDERS_SERVICE_URL}/orders/{order_id}/",
            headers=headers
        )
        response.raise_for_status()
        return response.json()