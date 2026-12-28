"""
Pydantic models for Task API.
"""

from typing import Optional
from pydantic import BaseModel, Field


class TaskBase(BaseModel):
    title: str = Field(..., min_length=1, max_length=200, examples=["Learn FastAPI"])
    description: Optional[str] = Field(None, examples=["Study FastAPI documentation and build a project"])
    completed: bool = Field(False, examples=[False])
    owner: Optional[str] = Field(None, max_length=100, examples=["john.doe@example.com"])


class TaskCreate(TaskBase):
    pass


class TaskUpdate(BaseModel):
    title: Optional[str] = Field(None, min_length=1, max_length=200)
    description: Optional[str] = None
    completed: Optional[bool] = None
    owner: Optional[str] = Field(None, max_length=100)


class Task(TaskBase):
    id: int

    model_config = {
        "from_attributes": True
    }
