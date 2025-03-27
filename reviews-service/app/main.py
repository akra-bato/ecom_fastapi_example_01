import os
from typing import Optional, List
import logging
from fastapi.middleware.cors import CORSMiddleware

from fastapi import FastAPI, APIRouter, Body, HTTPException, status
from fastapi.responses import Response, JSONResponse

from datetime import datetime
from pydantic import ConfigDict, BaseModel, Field, EmailStr
from pydantic.functional_validators import BeforeValidator

from typing_extensions import Annotated

from bson import ObjectId
import motor.motor_asyncio
from pymongo import ReturnDocument

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

app = FastAPI(openapi_url="/api/v1/reviews/openapi.json", docs_url="/api/v1/reviews/docs")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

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

PyObjectId = Annotated[str, BeforeValidator(str)]

class ReviewModel(BaseModel):
    id: Optional[PyObjectId] = Field(alias="_id", default=None)
    product_id: int = Field(...)
    user_id: int = Field(...)
    rating: float = Field(..., ge=1.0, le=10.0)
    comment: str = Field(...)
    created_at: datetime = Field(...)

class UpdateReviewModel(BaseModel):
    product_id: Optional[int] = None
    user_id: Optional[int] = None
    rating: Optional[float] = None
    comment: Optional[str] = None
    created_at: Optional[datetime] = None

class ReviewsCollection(BaseModel):
    reviews: List[ReviewModel]

reviews_router = APIRouter()

@reviews_router.get(
    "/",
    response_description="List all reviews",
    response_model=ReviewsCollection,
    response_model_by_alias=False,
)
async def list_reviews():
    logger.info("Fetching all reviews")
    return ReviewsCollection(reviews=await reviews_collection.find().to_list(1000))

@reviews_router.post(
    "/",
    response_description="Add new review",
    response_model=ReviewModel,
    status_code=status.HTTP_201_CREATED,
    response_model_by_alias=False,
)
async def create_review(review: ReviewModel = Body(...)):
    logger.info(f"Creating review for product_id: {review.product_id}")
    new_review = await reviews_collection.insert_one(
        review.model_dump(by_alias=True, exclude=["id"])
    )
    created_review = await reviews_collection.find_one(
        {"_id": new_review.inserted_id}
    )
    return created_review

@reviews_router.get(
    "/{id}",
    response_description="Get a single review",
    response_model=ReviewModel,
    response_model_by_alias=False,
)
async def show_review(id: str):
    logger.info(f"Fetching review with ID: {id}")
    try:
        if (review := await reviews_collection.find_one({"_id": ObjectId(id)})) is not None:
            return review
        raise HTTPException(status_code=404, detail=f"Review {id} not found")
    except Exception as e:
        logger.error(f"Error fetching review with ID {id}: {str(e)}")
        raise HTTPException(
            status_code=400, 
            detail=f"Недопустимый формат ID: {id}. ID должен быть 24-символьной шестнадцатеричной строкой."
        )

@reviews_router.put(
    "/{id}",
    response_description="Update a review",
    response_model=ReviewModel,
    response_model_by_alias=False,
)
async def update_review(id: str, review: UpdateReviewModel = Body(...)):
    logger.info(f"Updating review with ID: {id}")
    try:
        review_dict = {
            k: v for k, v in review.model_dump(by_alias=True).items() if v is not None
        }
        if len(review_dict) >= 1:
            update_result = await reviews_collection.find_one_and_update(
                {"_id": ObjectId(id)},
                {"$set": review_dict},
                return_document=ReturnDocument.AFTER,
            )
            if update_result is not None:
                return update_result
            raise HTTPException(status_code=404, detail=f"Review {id} not found")
        if (existing_review := await reviews_collection.find_one({"_id": ObjectId(id)})) is not None:
            return existing_review
        raise HTTPException(status_code=404, detail=f"Review {id} not found")
    except Exception as e:
        logger.error(f"Error updating review with ID {id}: {str(e)}")
        raise HTTPException(
            status_code=400, 
            detail=f"Недопустимый формат ID: {id}. ID должен быть 24-символьной шестнадцатеричной строкой."
        )

@reviews_router.delete(
    "/{id}",
    response_description="Delete a review",
)
async def delete_review(id: str):
    logger.info(f"Deleting review with ID: {id}")
    try:
        delete_result = await reviews_collection.delete_one({"_id": ObjectId(id)})
        if delete_result.deleted_count == 1:
            return Response(status_code=status.HTTP_204_NO_CONTENT)
        raise HTTPException(status_code=404, detail=f"Review {id} not found")
    except Exception as e:
        logger.error(f"Error deleting review with ID {id}: {str(e)}")
        raise HTTPException(
            status_code=400, 
            detail=f"Недопустимый формат ID: {id}. ID должен быть 24-символьной шестнадцатеричной строкой."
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

app.include_router(reviews_router, prefix='/api/v1/reviews', tags=['reviews'])