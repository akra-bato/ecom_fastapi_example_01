import os
from typing import Optional, List

from fastapi import FastAPI, APIRouter, Body, HTTPException, status
from fastapi.responses import Response

from datetime import datetime
from pydantic import ConfigDict, BaseModel, Field, EmailStr
from pydantic.functional_validators import BeforeValidator

from typing_extensions import Annotated

from bson import ObjectId
import motor.motor_asyncio
from pymongo import ReturnDocument

app = FastAPI(openapi_url="/api/v1/reviews/openapi.json", docs_url="/api/v1/reviews/docs")

DATABASE_URL = os.getenv("DATABASE_URL")

client = motor.motor_asyncio.AsyncIOMotorClient(DATABASE_URL)
db = client.reviews
reviews_collection = db.get_collection("reviews")

PyObjectId = Annotated[str, BeforeValidator(str)]


class ReviewModel(BaseModel):
    """
    Container for a single review record.
    """

    id: Optional[PyObjectId] = Field(alias="_id", default=None)
    product_id: int = Field(...)
    user_id: int = Field(...)
    rating: float = Field(..., ge=1.0, le=10.0)
    comment: str = Field(...)
    created_at: datetime = Field(...)


class UpdateReviewModel(BaseModel):
    """
    A set of optional updates to be made to a review in the database.
    """

    product_id: Optional[int] = None
    user_id: Optional[int] = None
    rating: Optional[float] = None
    comment: Optional[str] = None
    created_at: datetime = Field(...)

class ReviewsCollection(BaseModel):
    """
    A container holding a list of `ReviewModel` instances.

    This exists because providing a top-level array in a JSON response can be a [vulnerability](https://haacked.com/archive/2009/06/25/json-hijacking.aspx/)
    """

    reviews: List[ReviewModel]

@app.post(
    "/reviews/",
    response_description="Add new review",
    response_model=ReviewModel,
    status_code=status.HTTP_201_CREATED,
    response_model_by_alias=False,
)
async def create_review(review: ReviewModel = Body(...)):
    """
    Insert a new review record.

    A unique `id` will be created and provided in the response.
    """
    new_review = await reviews_collection.insert_one(
        review.model_dump(by_alias=True, exclude=["id"])
    )
    created_review = await reviews_collection.find_one(
        {"_id": new_review.inserted_id}
    )
    return created_review

@app.get(
    "/reviews/",
    response_description="List all reviews",
    response_model=ReviewsCollection,
    response_model_by_alias=False,
)
async def list_reviews():
    """
    List all of the review data in the database.

    The response is unpaginated and limited to 1000 results.
    """
    return ReviewsCollection(reviews=await reviews_collection.find().to_list(1000))


@app.get(
    "/reviews/{id}",
    response_description="Get a single review",
    response_model=ReviewModel,
    response_model_by_alias=False,
)
async def show_review(id: str):
    """
    Get the record for a specific review, looked up by `id`.
    """
    if (
        review := await reviews_collection.find_one({"_id": ObjectId(id)})
    ) is not None:
        return review

    raise HTTPException(status_code=404, detail=f"Review {id} not found")


@app.put(
    "/reviews/{id}",
    response_description="Update a review",
    response_model=ReviewModel,
    response_model_by_alias=False,
)
async def update_review(id: str, review: UpdateReviewModel = Body(...)):
    """
    Update individual fields of an existing review record.

    Only the provided fields will be updated.
    Any missing or `null` fields will be ignored.
    """
    review = {
        k: v for k, v in review.model_dump(by_alias=True).items() if v is not None
    }

    if len(review) >= 1:
        update_result = await reviews_collection.find_one_and_update(
            {"_id": ObjectId(id)},
            {"$set": review},
            return_document=ReturnDocument.AFTER,
        )
        if update_result is not None:
            return update_result
        else:
            raise HTTPException(status_code=404, detail=f"Review {id} not found")

    # The update is empty, but we should still return the matching document:
    if (existing_review := await reviews_collection.find_one({"_id": id})) is not None:
        return existing_review

    raise HTTPException(status_code=404, detail=f"Review {id} not found")


@app.delete("/reviews/{id}", response_description="Delete a review")
async def delete_review(id: str):
    """
    Remove a single review record from the database.
    """
    delete_result = await reviews_collection.delete_one({"_id": ObjectId(id)})

    if delete_result.deleted_count == 1:
        return Response(status_code=status.HTTP_204_NO_CONTENT)

    raise HTTPException(status_code=404, detail=f"Review {id} not found")

reviews = APIRouter()
app.include_router(reviews, prefix='/api/v1/reviews', tags=['reviews'])