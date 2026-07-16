from fastapi import APIRouter, Depends, Request, Query
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
from sqlalchemy.orm import Session
from typing import Optional

from ..database import get_db
from ..models import Pet, User
from ..utils.deps import get_current_user

router = APIRouter()
templates = Jinja2Templates(directory="app/templates")

@router.get("/pets", response_class=HTMLResponse)
async def pets_page(
    request: Request, 
    species: Optional[str] = None,
    breed: Optional[str] = None,
    gender: Optional[str] = None,
    size: Optional[str] = None,
    min_age: Optional[int] = Query(None, ge=0),
    max_age: Optional[int] = Query(None, le=30),
    good_with_children: Optional[bool] = None,
    good_with_dogs: Optional[bool] = None,
    good_with_cats: Optional[bool] = None,
    q: Optional[str] = None,
    db: Session = Depends(get_db), 
    user: User = Depends(get_current_user)
):
    query = db.query(Pet).filter(Pet.adoption_status == "available")
    
    if species:
        query = query.filter(Pet.species.ilike(f"%{species}%"))
    if breed:
        query = query.filter(Pet.breed.ilike(f"%{breed}%"))
    if gender:
        query = query.filter(Pet.gender == gender)
    if size:
        query = query.filter(Pet.size == size)
    if min_age is not None:
        query = query.filter(Pet.age >= min_age)
    if max_age is not None:
        query = query.filter(Pet.age <= max_age)
    if good_with_children:
        query = query.filter(Pet.good_with_children == True)
    if good_with_dogs:
        query = query.filter(Pet.good_with_dogs == True)
    if good_with_cats:
        query = query.filter(Pet.good_with_cats == True)
    if q:
        query = query.filter(Pet.name.ilike(f"%{q}%"))

    pets = query.all()
    
    # Passing current query params back for the UI filters to retain state
    filters = {
        "species": species,
        "breed": breed,
        "gender": gender,
        "size": size,
        "min_age": min_age,
        "max_age": max_age,
        "good_with_children": good_with_children,
        "good_with_dogs": good_with_dogs,
        "good_with_cats": good_with_cats,
        "q": q
    }
    
    return templates.TemplateResponse(request=request, name="pets/list.html", context={"request": request, "user": user, "pets": pets, "filters": filters}
    )

@router.get("/pets/{pet_id}", response_class=HTMLResponse)
async def pet_details(
    pet_id: int, 
    request: Request, 
    db: Session = Depends(get_db), 
    user: User = Depends(get_current_user)
):
    pet = db.query(Pet).filter(Pet.id == pet_id).first()
    related_pets = []
    if pet:
        related_pets = db.query(Pet).filter(
            Pet.species == pet.species, 
            Pet.id != pet_id,
            Pet.adoption_status == "available"
        ).limit(4).all()
        
    return templates.TemplateResponse(request=request, name="pets/details.html", context={"request": request, "user": user, "pet": pet, "related_pets": related_pets}
    )
