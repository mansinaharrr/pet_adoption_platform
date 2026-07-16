from fastapi import APIRouter, Depends, Request, Form, status
from fastapi.responses import HTMLResponse, RedirectResponse
from fastapi.templating import Jinja2Templates
from sqlalchemy.orm import Session

from ..database import get_db
from ..models import User, Pet, AdoptionRequest, VolunteerApplication
from ..utils.deps import get_current_user_required

router = APIRouter()
templates = Jinja2Templates(directory="app/templates")

@router.get("/dashboard", response_class=HTMLResponse)
async def dashboard(request: Request, db: Session = Depends(get_db), user: User = Depends(get_current_user_required)):
    if user.role == "admin":
        return RedirectResponse(url="/admin", status_code=status.HTTP_302_FOUND)
        
    adoption_requests = db.query(AdoptionRequest).filter(AdoptionRequest.user_id == user.id).all()
    volunteer_applications = db.query(VolunteerApplication).filter(VolunteerApplication.user_id == user.id).all()
    
    return templates.TemplateResponse(request=request, name="user/dashboard.html", context={
            "request": request, 
            "user": user, 
            "adoption_requests": adoption_requests,
            "volunteer_applications": volunteer_applications
        }
    )

@router.post("/adopt/{pet_id}")
async def adopt_pet(
    pet_id: int, 
    request: Request,
    message: str = Form(""),
    db: Session = Depends(get_db), 
    user: User = Depends(get_current_user_required)
):
    # Check if already requested
    existing = db.query(AdoptionRequest).filter(
        AdoptionRequest.pet_id == pet_id,
        AdoptionRequest.user_id == user.id
    ).first()
    
    if not existing:
        new_request = AdoptionRequest(
            pet_id=pet_id,
            user_id=user.id,
            message=message
        )
        db.add(new_request)
        db.commit()
    
    return RedirectResponse(url="/dashboard", status_code=status.HTTP_302_FOUND)

@router.post("/volunteer")
async def apply_volunteer(
    request: Request,
    opportunity: str = Form(...),
    motivation: str = Form(""),
    experience: str = Form(""),
    db: Session = Depends(get_db),
    user: User = Depends(get_current_user_required)
):
    app = VolunteerApplication(
        user_id=user.id,
        opportunity=opportunity,
        motivation=motivation,
        experience=experience
    )
    db.add(app)
    db.commit()
    return RedirectResponse(url="/dashboard", status_code=status.HTTP_302_FOUND)
