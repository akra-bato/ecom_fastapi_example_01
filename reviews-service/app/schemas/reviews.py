from typing import Optional, List
from typing_extensions import Annotated

from pydantic import ConfigDict, BaseModel, Field, EmailStr
from pydantic.functional_validators import BeforeValidator

from datetime import datetime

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
