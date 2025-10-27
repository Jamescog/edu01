from pydantic import BaseModel, EmailStr
from datetime import datetime
from typing import Optional


class UserCreate(BaseModel):
    name: str
    email: Optional[str] = None


class UserResponse(BaseModel):
    id: int
    name: str
    email: Optional[str]
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True


class ProgressCreate(BaseModel):
    user_id: int
    lesson: str
    score: int
    completed: Optional[bool] = False
    time_spent: Optional[int] = None


class ProgressResponse(BaseModel):
    id: int
    user_id: int
    lesson: str
    score: int
    completed: bool
    time_spent: Optional[int]
    created_at: datetime
    updated_at: datetime
    user: UserResponse

    class Config:
        from_attributes = True
