from pydantic import BaseModel, EmailStr, Field
from typing import Optional, List
from datetime import datetime
from .models import UserRole, AdoptionStatus, RequestStatus

# User Schemas
class UserBase(BaseModel):
    first_name: str
    last_name: str
    email: EmailStr
    phone: Optional[str] = None

class UserCreate(UserBase):
    password: str

class UserUpdate(BaseModel):
    first_name: Optional[str] = None
    last_name: Optional[str] = None
    phone: Optional[str] = None

class User(UserBase):
    id: int
    role: UserRole
    created_at: datetime

    class Config:
        from_attributes = True

class Token(BaseModel):
    access_token: str
    token_type: str

class TokenData(BaseModel):
    email: Optional[str] = None

# Rescue Center Schemas
class RescueCenterBase(BaseModel):
    name: str
    description: Optional[str] = None
    address: Optional[str] = None
    city: Optional[str] = None
    state: Optional[str] = None
    phone: Optional[str] = None
    email: Optional[str] = None
    website: Optional[str] = None
    image: Optional[str] = None

class RescueCenterCreate(RescueCenterBase):
    pass

class RescueCenterUpdate(RescueCenterBase):
    pass

class RescueCenter(RescueCenterBase):
    id: int

    class Config:
        from_attributes = True

# Pet Schemas
class PetBase(BaseModel):
    name: str
    species: str
    breed: Optional[str] = None
    gender: Optional[str] = None
    age: Optional[int] = None
    size: Optional[str] = None
    description: Optional[str] = None
    vaccinated: bool = False
    neutered: bool = False
    good_with_children: bool = False
    good_with_dogs: bool = False
    good_with_cats: bool = False
    image: Optional[str] = None
    adoption_status: AdoptionStatus = AdoptionStatus.available
    rescue_center_id: Optional[int] = None

class PetCreate(PetBase):
    pass

class PetUpdate(PetBase):
    pass

class Pet(PetBase):
    id: int
    created_at: datetime
    rescue_center: Optional[RescueCenter] = None

    class Config:
        from_attributes = True

# Adoption Request Schemas
class AdoptionRequestBase(BaseModel):
    message: Optional[str] = None

class AdoptionRequestCreate(AdoptionRequestBase):
    pet_id: int

class AdoptionRequest(AdoptionRequestBase):
    id: int
    pet_id: int
    user_id: int
    status: RequestStatus
    created_at: datetime

    class Config:
        from_attributes = True

class AdoptionRequestAdmin(AdoptionRequest):
    pet: Pet
    user: User

# Volunteer Application Schemas
class VolunteerApplicationBase(BaseModel):
    opportunity: str
    motivation: Optional[str] = None
    experience: Optional[str] = None

class VolunteerApplicationCreate(VolunteerApplicationBase):
    pass

class VolunteerApplication(VolunteerApplicationBase):
    id: int
    user_id: int
    status: RequestStatus

    class Config:
        from_attributes = True

class VolunteerApplicationAdmin(VolunteerApplication):
    user: User

# Donation Schemas
class DonationBase(BaseModel):
    amount: float

class DonationCreate(DonationBase):
    pass

class Donation(DonationBase):
    id: int
    user_id: Optional[int]
    created_at: datetime

    class Config:
        from_attributes = True
