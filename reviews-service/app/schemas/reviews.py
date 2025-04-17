from typing import Optional, List, ClassVar
from typing_extensions import Annotated

from pydantic import ConfigDict, BaseModel, Field, EmailStr
from pydantic.functional_validators import BeforeValidator

from datetime import datetime

# Base Models
class BaseConfig:
    from_attributes = True

PyObjectId = Annotated[str, BeforeValidator(str)]


class ReviewBase(BaseModel):
    id: Optional[PyObjectId] = Field(alias="_id", default=None)
    product_id: int = Field(...)
    user_id: int = Field(...)
    rating: float = Field(..., ge=1.0, le=10.0)
    comment: str = Field(...)
    created_at: datetime = Field(...)

    class Config(BaseConfig):
        pass
    

class UpdateReviewBase(BaseModel):
    product_id: Optional[int] = None
    user_id: Optional[int] = None
    rating: Optional[float] = None
    comment: Optional[str] = None
    created_at: Optional[datetime] = None

    class Config(BaseConfig):
        pass


class ReviewOut(BaseModel):
    message: str
    data: ReviewBase
    
    class Config(BaseConfig):
        pass    


class ReviewsOut(BaseModel):
    message: str
    data: List[ReviewBase]

    class Config(BaseConfig):
        pass


class ReviewOutDelete(BaseModel):
    message: str