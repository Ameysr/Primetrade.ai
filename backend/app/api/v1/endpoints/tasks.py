from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from sqlalchemy import and_
from app.database import get_db
from app.models.user import User as UserModel
from app.models.task import Task as TaskModel
from app.schemas.task import Task as TaskSchema, TaskCreate, TaskUpdate
from app.utils.dependencies import get_current_user, require_role
from app.utils.exceptions import TaskNotFoundException, ForbiddenException


router = APIRouter(prefix="/tasks", tags=["Tasks"])


@router.get("/", response_model=list[TaskSchema])
def get_tasks(
    skip: int = 0, 
    limit: int = 100, 
    current_user: UserModel = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Get all tasks for the current user."""
    if current_user.role == "admin":
        # Admin can see all tasks
        tasks = db.query(TaskModel).offset(skip).limit(limit).all()
    else:
        # Regular user can only see their own tasks
        tasks = db.query(TaskModel).filter(TaskModel.user_id == current_user.id).offset(skip).limit(limit).all()
    
    return tasks


@router.get("/{task_id}", response_model=TaskSchema)
def get_task(
    task_id: int, 
    current_user: UserModel = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Get a specific task by ID."""
    task = db.query(TaskModel).filter(TaskModel.id == task_id).first()
    
    if not task:
        raise TaskNotFoundException()
    
    # Check if user owns the task or is admin
    if task.user_id != current_user.id and current_user.role != "admin":
        raise ForbiddenException()
    
    return task


@router.post("/", response_model=TaskSchema, status_code=status.HTTP_201_CREATED)
def create_task(
    task: TaskCreate, 
    current_user: UserModel = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Create a new task."""
    db_task = TaskModel(**task.dict(), user_id=current_user.id)
    db.add(db_task)
    db.commit()
    db.refresh(db_task)
    
    return db_task


@router.put("/{task_id}", response_model=TaskSchema)
def update_task(
    task_id: int,
    task_update: TaskUpdate,
    current_user: UserModel = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Update a task."""
    db_task = db.query(TaskModel).filter(TaskModel.id == task_id).first()
    
    if not db_task:
        raise TaskNotFoundException()
    
    # Check if user owns the task or is admin
    if db_task.user_id != current_user.id and current_user.role != "admin":
        raise ForbiddenException()
    
    # Update fields that are provided
    update_data = task_update.dict(exclude_unset=True)
    for field, value in update_data.items():
        setattr(db_task, field, value)
    
    db.commit()
    db.refresh(db_task)
    
    return db_task


@router.delete("/{task_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_task(
    task_id: int,
    current_user: UserModel = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Delete a task."""
    task = db.query(TaskModel).filter(TaskModel.id == task_id).first()
    
    if not task:
        raise TaskNotFoundException()
    
    # Check if user owns the task or is admin
    if task.user_id != current_user.id and current_user.role != "admin":
        raise ForbiddenException()
    
    db.delete(task)
    db.commit()
    
    return {"message": "Task deleted successfully"}


@router.get("/admin/all", response_model=list[TaskSchema], dependencies=[Depends(require_role("admin"))])
def get_all_tasks_admin(
    skip: int = 0, 
    limit: int = 100, 
    db: Session = Depends(get_db)
):
    """Get all tasks (admin only)."""
    tasks = db.query(TaskModel).offset(skip).limit(limit).all()
    return tasks