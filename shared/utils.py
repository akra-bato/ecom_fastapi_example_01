import httpx, os

CATALOG_SERVICE_URL = os.getenv('CATALOG_SERVICE_URL')

async def fetch_product_info(product_id: int) -> dict:
    async with httpx.AsyncClient() as client:
        response = await client.get(f"{CATALOG_SERVICE_URL}/products/{product_id}/")
        response.raise_for_status()
        return response.json()

async def fetch_category_info(category_id: int) -> dict:
    async with httpx.AsyncClient() as client:
        response = await client.get(f"{CATALOG_SERVICE_URL}/categories/{category_id}/")
        response.raise_for_status()
        return response.json()