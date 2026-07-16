from fastapi import APIRouter, Depends, Request
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
from sqlalchemy.orm import Session
from sqlalchemy import func

from ..database import get_db
from ..models import Pet, RescueCenter, User, AdoptionRequest
from ..utils.deps import get_current_user

router = APIRouter()
templates = Jinja2Templates(directory="app/templates")

@router.get("/", response_class=HTMLResponse)
async def landing_page(request: Request, db: Session = Depends(get_db), user: User = Depends(get_current_user)):
    # Fetch featured pets (e.g. older ones or specific criteria, here we'll just take first 3)
    featured_pets = db.query(Pet).order_by(Pet.id).limit(3).all()
    # Fetch recently added pets
    recent_pets = db.query(Pet).order_by(Pet.created_at.desc()).limit(4).all()
    # Fetch a featured center
    featured_center = db.query(RescueCenter).first()
    # Fetch some rescue centers
    rescue_centers = db.query(RescueCenter).limit(3).all()
    
    stats = {
        "pets_adopted": db.query(Pet).filter(Pet.adoption_status == "adopted").count(),
        "pets_available": db.query(Pet).filter(Pet.adoption_status == "available").count(),
        "rescue_centers": db.query(RescueCenter).count()
    }
    
    return templates.TemplateResponse(request=request, name="pages/landing.html", context={
            "request": request, 
            "user": user, 
            "featured_pets": featured_pets,
            "recent_pets": recent_pets,
            "featured_center": featured_center,
            "rescue_centers": rescue_centers,
            "stats": stats
        }
    )

@router.get("/get-involved", response_class=HTMLResponse)
async def get_involved_page(request: Request, user: User = Depends(get_current_user)):
    return templates.TemplateResponse(request=request, name="pages/get_involved.html", context={"request": request, "user": user})

@router.get("/get-involved/volunteer", response_class=HTMLResponse)
async def volunteer_page(request: Request, user: User = Depends(get_current_user)):
    return templates.TemplateResponse(request=request, name="pages/volunteer.html", context={"request": request, "user": user})

@router.get("/get-involved/donate", response_class=HTMLResponse)
async def donate_page(request: Request, user: User = Depends(get_current_user)):
    return templates.TemplateResponse(request=request, name="pages/donate.html", context={"request": request, "user": user})

@router.get("/get-involved/events", response_class=HTMLResponse)
async def events_page(request: Request, user: User = Depends(get_current_user)):
    return templates.TemplateResponse(request=request, name="pages/events.html", context={"request": request, "user": user})

@router.get("/resources", response_class=HTMLResponse)
async def resources_page(request: Request, user: User = Depends(get_current_user)):
    return templates.TemplateResponse(request=request, name="pages/resources.html", context={"request": request, "user": user})

@router.get("/resources/pet-care", response_class=HTMLResponse)
async def pet_care_page(request: Request, user: User = Depends(get_current_user)):
    return templates.TemplateResponse(request=request, name="pages/pet_care.html", context={"request": request, "user": user})

@router.get("/about", response_class=HTMLResponse)
async def about_page(request: Request, user: User = Depends(get_current_user)):
    return templates.TemplateResponse(request=request, name="pages/about.html", context={"request": request, "user": user})

@router.get("/mission", response_class=HTMLResponse)
async def mission_page(request: Request, user: User = Depends(get_current_user)):
    return templates.TemplateResponse(request=request, name="pages/mission.html", context={"request": request, "user": user})

@router.get("/contact", response_class=HTMLResponse)
async def contact_page(request: Request, user: User = Depends(get_current_user)):
    return templates.TemplateResponse(request=request, name="pages/contact.html", context={"request": request, "user": user})

@router.get("/privacy", response_class=HTMLResponse)
async def privacy_page(request: Request, user: User = Depends(get_current_user)):
    return templates.TemplateResponse(request=request, name="pages/privacy.html", context={"request": request, "user": user})

@router.get("/terms", response_class=HTMLResponse)
async def terms_page(request: Request, user: User = Depends(get_current_user)):
    return templates.TemplateResponse(request=request, name="pages/terms.html", context={"request": request, "user": user})

@router.get("/success-stories", response_class=HTMLResponse)
async def success_stories_page(request: Request, user: User = Depends(get_current_user)):
    return templates.TemplateResponse(request=request, name="pages/success_stories.html", context={"request": request, "user": user})

@router.get("/rescue-centers", response_class=HTMLResponse)
async def rescue_centers_page(request: Request, db: Session = Depends(get_db), user: User = Depends(get_current_user)):
    centers = db.query(RescueCenter).all()
    return templates.TemplateResponse(request=request, name="pages/rescue_centers.html", context={"request": request, "user": user, "centers": centers}
    )

@router.get("/rescue-centers/{center_id}", response_class=HTMLResponse)
async def rescue_center_details(center_id: int, request: Request, db: Session = Depends(get_db), user: User = Depends(get_current_user)):
    center = db.query(RescueCenter).filter(RescueCenter.id == center_id).first()
    pets = db.query(Pet).filter(Pet.rescue_center_id == center_id).all()
    return templates.TemplateResponse(request=request, name="pages/rescue_center_details.html", context={"request": request, "user": user, "center": center, "pets": pets}
    )
