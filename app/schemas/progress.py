from pydantic import BaseModel
from datetime import datetime
from typing import Optional
from app.schemas.user import UserResponse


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
