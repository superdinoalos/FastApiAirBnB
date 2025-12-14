from pydantic import BaseModel, Field, EmailStr, validator, ConfigDict
from typing import Optional, List
from enum import Enum as PyEnum
from datetime import datetime, date




class RoleChoices(str, PyEnum):
    guest = 'guest'
    host = 'host'
    admin = 'admin'


class PropertyTypeChoices(str, PyEnum):
    apartment = 'apartment'
    house = 'house'
    studio = 'studio'


class PropertyRuleChoices(str, PyEnum):
    no_smoking = 'no_smoking'
    pets_allowed = 'pets_allowed'


class BookingStatusChoices(str, PyEnum):
    pending = 'pending'
    approved = 'approved'
    rejected = 'rejected'
    cancelled = 'cancelled'



ModelConfig = ConfigDict(from_attributes=True)



class UserProfileOutSchema(BaseModel):
    id: int
    username: str
    email: EmailStr
    role: RoleChoices
    phone_number: Optional[str] = None
    avatar: Optional[str] = None
    created_date: datetime

    model_config = ModelConfig




class AmenityBaseSchema(BaseModel):
    name: str = Field(..., max_length=100)
    icon: Optional[str] = None


class AmenityOutSchema(AmenityBaseSchema):
    id: int

    model_config = ModelConfig


class AmenityCreateSchema(AmenityBaseSchema):
    pass


class AmenityUpdateSchema(BaseModel):
    name: Optional[str] = Field(None, max_length=100)
    icon: Optional[str] = None




class ImageBaseSchema(BaseModel):
    url: str
    description: Optional[str] = None


class ImageOutSchema(ImageBaseSchema):
    id: int
    property_id: int

    model_config = ModelConfig


class ImageCreateSchema(ImageBaseSchema):
    property_id: int




class PropertyBaseSchema(BaseModel):
    title: str = Field(..., max_length=255)
    description: str = Field(..., max_length=3000)
    # Поля для перевода
    title_en: Optional[str] = Field(None, max_length=255)
    description_en: Optional[str] = Field(None, max_length=3000)

    price_per_night: float = Field(..., gt=0)
    city: str
    address: str
    property_type: PropertyTypeChoices

    rules: List[PropertyRuleChoices] = []
    max_guests: int = Field(..., ge=1)
    bedrooms: int = Field(..., ge=0)
    bathrooms: int = Field(..., ge=0)
    is_active: bool = True


class PropertyCreateSchema(PropertyBaseSchema):

    owner_id: int

    amenity_ids: List[int] = Field(default_factory=list)


class PropertyUpdateSchema(BaseModel):
    title: Optional[str] = Field(None, max_length=255)
    description: Optional[str] = Field(None, max_length=3000)
    price_per_night: Optional[float] = Field(None, gt=0)
    city: Optional[str] = None
    address: Optional[str] = None
    property_type: Optional[PropertyTypeChoices] = None
    rules: Optional[List[PropertyRuleChoices]] = None
    max_guests: Optional[int] = Field(None, ge=1)
    bedrooms: Optional[int] = Field(None, ge=0)
    bathrooms: Optional[int] = Field(None, ge=0)
    is_active: Optional[bool] = None

    amenity_ids: Optional[List[int]] = None


class PropertyDetailSchema(PropertyBaseSchema):

    id: int
    owner_id: int


    owner: UserProfileOutSchema
    images: List[ImageOutSchema] = []
    amenities: List[AmenityOutSchema] = []

    model_config = ModelConfig




class BookingBaseSchema(BaseModel):
    property_id: int
    check_in: date
    check_out: date

    @validator('check_out')
    def validate_dates(cls, v, values):
        if 'check_in' in values and v <= values['check_in']:
            raise ValueError("Дата выезда должна быть позже даты заезда.")
        return v


class BookingCreateSchema(BookingBaseSchema):
    guest_id: int


class BookingUpdateSchema(BaseModel):
    status: Optional[BookingStatusChoices] = None
    check_in: Optional[date] = None
    check_out: Optional[date] = None


class BookingOutSchema(BookingBaseSchema):
    id: int
    guest_id: int
    status: BookingStatusChoices = BookingStatusChoices.pending
    created_at: datetime


    property: PropertyDetailSchema
    guest: UserProfileOutSchema

    model_config = ModelConfig




class ReviewBaseSchema(BaseModel):
    property_id: int
    rating: int = Field( ge=1, le=5)
    comment: Optional[str] = Field(None, max_length=1000)


class ReviewCreateSchema(ReviewBaseSchema):
    guest_id: int


class ReviewUpdateSchema(BaseModel):
    rating: Optional[int] = Field(None, ge=1, le=5)
    comment: Optional[str] = Field(None, max_length=1000)


class ReviewOutSchema(ReviewBaseSchema):
    id: int
    guest_id: int
    created_at: datetime


    property: PropertyDetailSchema
    guest: UserProfileOutSchema

    model_config = ModelConfig