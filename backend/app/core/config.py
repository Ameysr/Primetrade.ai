from pydantic_settings import BaseSettings
from typing import Optional


class Settings(BaseSettings):
    # Application settings
    APP_NAME: str = "Task Management API"
    DEBUG: bool = False
    
    # Database settings - Using SQLite for simplicity
    DATABASE_URL: str = "sqlite:///./task_management.db"  # Override with environment variable
    
    # Security settings
    SECRET_KEY: str = "09d25e094faa6ca2556c818166b7a9563b93f7099f6f0f4caa6cf63b88e8d3e7"
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 30

    # CORS settings
    FRONTEND_URL: str = "http://localhost:5173"
    
    # Admin user settings
    ADMIN_USERNAME: str = "admin"
    ADMIN_EMAIL: str = "admin@gmail.com"
    ADMIN_PASSWORD: str = "Admin@123"

    class Config:
        env_file = ".env"


settings = Settings()