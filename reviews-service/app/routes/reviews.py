from fastapi.security import HTTPBearer
from fastapi.security.http import HTTPAuthorizationCredentials
from fastapi import APIRouter, Depends, Body, HTTPException, status
from fastapi.responses import Response
import httpx

from bson import ObjectId
from pymongo import ReturnDocument

from app.schemas.reviews import ReviewBase, UpdateReviewBase, ReviewOut, ReviewsOut, ReviewOutDelete
from app.db.session import reviews_collection
from app.utils.logger import logger

from shared.utils import fetch_product_info
from app.utils.responses import ResponseHandler


auth_scheme = HTTPBearer()

reviews = APIRouter(prefix='/api/v1/reviews', tags=['reviews'])


# Get All Reviews
@reviews.get(
    "/",
    response_description="List all reviews",
    response_model=ReviewsOut,
    response_model_by_alias=False,
)
async def list_reviews():
    message = "List all reviews"
    reviews = await reviews_collection.find().to_list(1000)
    return ResponseHandler.success(message, reviews)


# Get Review By ID
@reviews.get(
    "/{id}",
    response_description="Get a single review",
    response_model=ReviewOut,
    response_model_by_alias=False,
)
async def show_review(id: str):
    try:
        review = await reviews_collection.find_one({"_id": ObjectId(id)})
        if review is None:
            return ResponseHandler.not_found_error("Review", id)
    except Exception as e:
        return ResponseHandler.bad_request("Review", id)
    return ResponseHandler.get_single_success("Review", id, review)


# Create New Review
@reviews.post(
    "/",
    response_description="Add new review",
    response_model=ReviewOut,
    response_model_exclude_unset=True,
    response_model_by_alias=False,
    status_code=status.HTTP_201_CREATED,
)
async def create_review(
    review: ReviewBase = Body(...),
    token: HTTPAuthorizationCredentials = Depends(auth_scheme)
):
    product_id = review.product_id
    try:
        product = await fetch_product_info(token.credentials, product_id)
    except httpx.HTTPStatusError:
        return ResponseHandler.not_found_error("Product", product_id)

    new_review = await reviews_collection.insert_one(
        review.model_dump(by_alias=True, exclude=["id"])
    )
    review = await reviews_collection.find_one(
        {"_id": new_review.inserted_id}
    )
    return ResponseHandler.create_success("Review", new_review.inserted_id, review) 


# Update Existing Review By ID
@reviews.put(
    "/{id}",
    response_description="Update a review",
    response_model=ReviewOut,
    response_model_exclude_unset=True,
    response_model_by_alias=False,
)
async def update_review(
    id: str, 
    review: UpdateReviewBase = Body(...),
    token: HTTPAuthorizationCredentials = Depends(auth_scheme)    
):
    product_id = review.product_id
    try:
        product = await fetch_product_info(token.credentials, product_id)
    except httpx.HTTPStatusError:
        return ResponseHandler.not_found_error("Product", product_id)
    
    try:
        review_dict = {
            k: v for k, v in review.model_dump(by_alias=True).items() if v is not None
        }
        if len(review_dict) >= 1:
            review = await reviews_collection.find_one_and_update(
                {"_id": ObjectId(id)},
                {"$set": review_dict},
                return_document=ReturnDocument.AFTER,
            )
            if review is None:
                return ResponseHandler.not_found_error("Review", id)

        review = await reviews_collection.find_one({"_id": ObjectId(id)})
        if review is None:
            return ResponseHandler.not_found_error("Review", id)
        
    except Exception as e:
        return ResponseHandler.bad_request("Review", id)

    return ResponseHandler.update_success("Review", id, review)
        

# Delete Review By ID
@reviews.delete(
    "/{id}",
    response_description="Delete a review",
    response_model=ReviewOutDelete,    
)
async def delete_review(id: str):
    try:
        review = await reviews_collection.delete_one({"_id": ObjectId(id)})
        if review.deleted_count == 1:
            return ResponseHandler.delete_success("Review", id)
        return ResponseHandler.not_found_error("Review", id)

    except Exception as e:
        return ResponseHandler.bad_request("Review", id)

    