from fastapi import APIRouter, Body, HTTPException, status
from fastapi.responses import Response
import httpx, os

from bson import ObjectId
from pymongo import ReturnDocument

from app.api.models import ReviewModel, UpdateReviewModel, ReviewsCollection
from app.api.db import reviews_collection
from app.api.logger import logger

from shared.utils import fetch_product_info

CATALOG_SERVICE_URL = os.getenv('CATALOG_SERVICE_URL')

# async def fetch_product_info(product_id: int) -> dict:
#     async with httpx.AsyncClient() as client:
#         response = await client.get(f"{CATALOG_SERVICE_URL}/products/{product_id}/")
#         response.raise_for_status()
#         return response.json()

# ORDERS_SERVICE_URL = "http://orders_service:8000/api/v1/catalog"

# async def fetch_order_info(order_id: int) -> dict:
#     async with httpx.AsyncClient() as client:
#         response = await client.get(f"{ORDERS_SERVICE_URL}/orders/{order_id}/")
#         response.raise_for_status()
#         return response.json()

reviews = APIRouter()

@reviews.get(
    "/",
    response_description="List all reviews",
    response_model=ReviewsCollection,
    response_model_by_alias=False,
)
async def list_reviews():
    logger.info("Fetching all reviews")
    return ReviewsCollection(reviews=await reviews_collection.find().to_list(1000))

@reviews.post(
    "/",
    response_description="Add new review",
    response_model=ReviewModel,
    response_model_by_alias=False,
    status_code=status.HTTP_201_CREATED,
)
async def create_review(review: ReviewModel = Body(...)):
    logger.info(f"Creating review for product_id: {review.product_id}")
    product_id = review.product_id
    try:
        product = await fetch_product_info(product_id)
    except httpx.HTTPStatusError:
        raise HTTPException(status_code=404, detail=f"Product {product_id} not found")    
    new_review = await reviews_collection.insert_one(
        review_dict = review.model_dump(by_alias=True, exclude=["id"])
    )
    created_review = await reviews_collection.find_one(
        {"_id": new_review.inserted_id}
    )
    return created_review

@reviews.get(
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

@reviews.put(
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

@reviews.delete(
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