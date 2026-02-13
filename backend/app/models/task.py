# Task model is defined in user.py file as both models are interdependent
# This file exists to maintain the project structure
from .user import Task

__all__ = ["Task"]