from fastapi import FastAPI
from fastapi.responses import JSONResponse

from fastapi.middleware.cors import CORSMiddleware

from app.crud.reviews import reviews
from app.models.db import reviews_collection
from app.utils.logger import logger

app = FastAPI(openapi_url="/api/v1/reviews/openapi.json", docs_url="/api/v1/reviews/docs")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/health", response_description="Проверка работоспособности подключения")
async def health_check():
    """Проверка работоспособности API."""
    try:
        await reviews_collection.find_one()
        logger.info("Health check passed")
        return {"status": "healthy", "database": "connected"}
    except Exception as e:
        logger.error(f"Health check failed: {str(e)}")
        return JSONResponse(
            status_code=500,
            content={"status": "unhealthy", "error": str(e)}
        )

app.include_router(reviews, prefix='/api/v1/reviews', tags=['reviews'])