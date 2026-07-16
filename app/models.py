from sqlalchemy import Column, Integer, String, Boolean, ForeignKey, Float, DateTime, Text, Enum
from sqlalchemy.orm import relationship
from datetime import datetime
import enum
from .database import Base

class UserRole(str, enum.Enum):
    user = "user"
    admin = "admin"

class AdoptionStatus(str, enum.Enum):
    available = "available"
    pending = "pending"
    adopted = "adopted"

class RequestStatus(str, enum.Enum):
    pending = "pending"
    approved = "approved"
    rejected = "rejected"

class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    first_name = Column(String(50), nullable=False)
    last_name = Column(String(50), nullable=False)
    email = Column(String(100), unique=True, index=True, nullable=False)
    password_hash = Column(String(200), nullable=False)
    phone = Column(String(20))
    role = Column(String(20), default=UserRole.user.value)
    created_at = Column(DateTime, default=datetime.utcnow)

    adoption_requests = relationship("AdoptionRequest", back_populates="user")
    volunteer_applications = relationship("VolunteerApplication", back_populates="user")
    donations = relationship("Donation", back_populates="user")

class RescueCenter(Base):
    __tablename__ = "rescue_centers"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100), nullable=False)
    description = Column(Text)
    address = Column(String(200))
    city = Column(String(100))
    state = Column(String(50))
    phone = Column(String(20))
    email = Column(String(100))
    website = Column(String(100))
    image = Column(String(255))

    pets = relationship("Pet", back_populates="rescue_center")

class Pet(Base):
    __tablename__ = "pets"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100), nullable=False)
    species = Column(String(50), nullable=False)
    breed = Column(String(100))
    gender = Column(String(20))
    age = Column(Integer)
    size = Column(String(50))
    description = Column(Text)
    vaccinated = Column(Boolean, default=False)
    neutered = Column(Boolean, default=False)
    good_with_children = Column(Boolean, default=False)
    good_with_dogs = Column(Boolean, default=False)
    good_with_cats = Column(Boolean, default=False)
    image = Column(String(255))
    adoption_status = Column(String(20), default=AdoptionStatus.available.value)
    created_at = Column(DateTime, default=datetime.utcnow)
    
    rescue_center_id = Column(Integer, ForeignKey("rescue_centers.id"))
    rescue_center = relationship("RescueCenter", back_populates="pets")
    
    adoption_requests = relationship("AdoptionRequest", back_populates="pet")

class AdoptionRequest(Base):
    __tablename__ = "adoption_requests"

    id = Column(Integer, primary_key=True, index=True)
    pet_id = Column(Integer, ForeignKey("pets.id"), nullable=False)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    message = Column(Text)
    status = Column(String(20), default=RequestStatus.pending.value)
    created_at = Column(DateTime, default=datetime.utcnow)

    pet = relationship("Pet", back_populates="adoption_requests")
    user = relationship("User", back_populates="adoption_requests")

class VolunteerApplication(Base):
    __tablename__ = "volunteer_applications"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    opportunity = Column(String(100), nullable=False)
    motivation = Column(Text)
    experience = Column(Text)
    status = Column(String(20), default=RequestStatus.pending.value)

    user = relationship("User", back_populates="volunteer_applications")

class Donation(Base):
    __tablename__ = "donations"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=True)
    amount = Column(Float, nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow)

    user = relationship("User", back_populates="donations")
