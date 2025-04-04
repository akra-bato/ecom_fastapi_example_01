import os
import motor.motor_asyncio

from app.utils.logger import logger

DATABASE_URL = os.getenv("DATABASE_URL")
logger.info(f"Attempting to connect to MongoDB with URL: {DATABASE_URL}")

try:
    client = motor.motor_asyncio.AsyncIOMotorClient(DATABASE_URL)
    db = client.reviews
    reviews_collection = db.get_collection("reviews")
    logger.info("Successfully connected to MongoDB")
except Exception as e:
    logger.error(f"Failed to connect to MongoDB: {str(e)}")
    raise
