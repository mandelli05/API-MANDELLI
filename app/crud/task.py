"""
CRUD operations for Task model.
"""

from typing import List, Optional
from sqlalchemy.orm import Session

from app import models, schemas


def get(db: Session, id: int) -> Optional[models.Task]:
    """
    Get a task by ID.
    """
    return db.query(models.Task).filter(models.Task.id == id).first()


def get_multi(
    db: Session, *, skip: int = 0, limit: int = 100
) -> List[models.Task]:
    """
    Get multiple tasks with pagination.
    """
    return db.query(models.Task).offset(skip).limit(limit).all()


def create(db: Session, *, obj_in: schemas.TaskCreate) -> models.Task:
    """
    Create a new task.
    """
    db_obj = models.Task(
        title=obj_in.title,
        description=obj_in.description,
        completed=obj_in.completed,
        owner=obj_in.owner
    )
    db.add(db_obj)
    db.commit()
    db.refresh(db_obj)
    return db_obj


def update(
    db: Session, *, db_obj: models.Task, obj_in: schemas.TaskUpdate
) -> models.Task:
    """
    Update a task.
    """
    update_data = obj_in.model_dump(exclude_unset=True)
    for field, value in update_data.items():
        setattr(db_obj, field, value)
    db.add(db_obj)
    db.commit()
    db.refresh(db_obj)
    return db_obj


def remove(db: Session, *, id: int) -> models.Task:
    """
    Delete a task by ID.
    """
    obj = db.query(models.Task).get(id)
    db.delete(obj)
    db.commit()
    return obj