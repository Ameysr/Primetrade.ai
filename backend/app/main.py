from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.api.v1.api import api_router
from app.core.config import settings
from app.database import Base, engine
from app.models import *  # Import all models to register them with Base


# Create FastAPI app instance
app = FastAPI(
    title=settings.APP_NAME,
    description="A secure, scalable task management API with authentication and role-based access.",
    version="1.0.0"
)


# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=[settings.FRONTEND_URL, "http://localhost:3000", "http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
    # Expose authorization header for JWT
    expose_headers=["Authorization"]
)


# Event handler to create tables on startup
@app.on_event("startup")
def startup_event():
    Base.metadata.create_all(bind=engine)


# Include API routes
app.include_router(api_router)


@app.get("/")
def read_root():
    return {"message": f"Welcome to {settings.APP_NAME}"}


@app.get("/health")
def health_check():
    return {"status": "healthy", "service": "task-management-api"}