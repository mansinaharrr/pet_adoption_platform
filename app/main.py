from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates

from .database import engine, Base
from .controllers import auth_controller, page_controller, pet_controller, user_controller, admin_controller
import os

# Create DB tables (if not using Alembic for everything)
Base.metadata.create_all(bind=engine)

app = FastAPI(title="PawsHome")

# Ensure uploads directory exists
os.makedirs("app/uploads", exist_ok=True)

# Mount static directories
app.mount("/static", StaticFiles(directory="app/static"), name="static")
app.mount("/uploads", StaticFiles(directory="app/uploads"), name="uploads")

# Include routers
app.include_router(auth_controller.router, tags=["auth"])
app.include_router(page_controller.router, tags=["pages"])
app.include_router(pet_controller.router, tags=["pets"])
app.include_router(user_controller.router, tags=["user"])
app.include_router(admin_controller.router, tags=["admin"])
