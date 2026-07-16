from fastapi import APIRouter, Depends, Request, Form, status, UploadFile, File
from fastapi.responses import HTMLResponse, RedirectResponse
from fastapi.templating import Jinja2Templates
from sqlalchemy.orm import Session
import os
import shutil

from ..database import get_db
from ..models import User, Pet, RescueCenter, AdoptionRequest, VolunteerApplication, AdoptionStatus, RequestStatus
from ..utils.deps import get_admin_user

router = APIRouter(prefix="/admin")
templates = Jinja2Templates(directory="app/templates")

def save_upload_file(upload_file: UploadFile, destination: str):
    try:
        with open(destination, "wb") as buffer:
            shutil.copyfileobj(upload_file.file, buffer)
    finally:
        upload_file.file.close()

@router.get("/", response_class=HTMLResponse)
async def admin_dashboard(request: Request, db: Session = Depends(get_db), admin: User = Depends(get_admin_user)):
    stats = {
        "users": db.query(User).count(),
        "pets": db.query(Pet).count(),
        "centers": db.query(RescueCenter).count(),
        "requests": db.query(AdoptionRequest).count()
    }
    return templates.TemplateResponse(request=request, name="admin/dashboard.html", context={"request": request, "user": admin, "stats": stats}
    )

# Rescue Centers
@router.get("/centers", response_class=HTMLResponse)
async def admin_centers(request: Request, db: Session = Depends(get_db), admin: User = Depends(get_admin_user)):
    centers = db.query(RescueCenter).all()
    return templates.TemplateResponse(request=request, name="admin/centers.html", context={"request": request, "user": admin, "centers": centers})

@router.post("/centers")
async def add_center(
    request: Request,
    name: str = Form(...),
    description: str = Form(""),
    address: str = Form(""),
    city: str = Form(""),
    state: str = Form(""),
    phone: str = Form(""),
    email: str = Form(""),
    website: str = Form(""),
    file: UploadFile = File(None),
    db: Session = Depends(get_db),
    admin: User = Depends(get_admin_user)
):
    image_url = None
    if file and file.filename:
        filename = f"center_{file.filename}"
        file_path = f"app/uploads/{filename}"
        save_upload_file(file, file_path)
        image_url = f"/uploads/{filename}"
        
    center = RescueCenter(
        name=name, description=description, address=address, city=city,
        state=state, phone=phone, email=email, website=website, image=image_url
    )
    db.add(center)
    db.commit()
    return RedirectResponse(url="/admin/centers", status_code=status.HTTP_302_FOUND)

# Pets
@router.get("/pets", response_class=HTMLResponse)
async def admin_pets(request: Request, db: Session = Depends(get_db), admin: User = Depends(get_admin_user)):
    pets = db.query(Pet).all()
    centers = db.query(RescueCenter).all()
    return templates.TemplateResponse(request=request, name="admin/pets.html", context={"request": request, "user": admin, "pets": pets, "centers": centers})

@router.post("/pets")
async def add_pet(
    request: Request,
    name: str = Form(...),
    species: str = Form(...),
    breed: str = Form(""),
    gender: str = Form(""),
    age: int = Form(0),
    size: str = Form(""),
    description: str = Form(""),
    rescue_center_id: int = Form(...),
    file: UploadFile = File(None),
    db: Session = Depends(get_db),
    admin: User = Depends(get_admin_user)
):
    image_url = None
    if file and file.filename:
        filename = f"pet_{file.filename}"
        file_path = f"app/uploads/{filename}"
        save_upload_file(file, file_path)
        image_url = f"/uploads/{filename}"
        
    pet = Pet(
        name=name, species=species, breed=breed, gender=gender, age=age,
        size=size, description=description, rescue_center_id=rescue_center_id,
        image=image_url
    )
    db.add(pet)
    db.commit()
    return RedirectResponse(url="/admin/pets", status_code=status.HTTP_302_FOUND)

# Adoption Requests
@router.get("/requests", response_class=HTMLResponse)
async def admin_requests(request: Request, db: Session = Depends(get_db), admin: User = Depends(get_admin_user)):
    requests = db.query(AdoptionRequest).all()
    return templates.TemplateResponse(request=request, name="admin/requests.html", context={"request": request, "user": admin, "requests": requests})

@router.post("/requests/{req_id}/status")
async def update_request_status(
    req_id: int, 
    status_val: str = Form(...), 
    db: Session = Depends(get_db), 
    admin: User = Depends(get_admin_user)
):
    req = db.query(AdoptionRequest).filter(AdoptionRequest.id == req_id).first()
    if req:
        req.status = status_val
        if status_val == RequestStatus.approved.value:
            req.pet.adoption_status = AdoptionStatus.adopted.value
        db.commit()
    return RedirectResponse(url="/admin/requests", status_code=status.HTTP_302_FOUND)
