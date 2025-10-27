from pydantic import BaseModel, EmailStr
from datetime import datetime
from typing import Optional


class UserCreate(BaseModel):
    name: str
    email: Optional[EmailStr]


class UserResponse(BaseModel):
    id: int
    name: str
    email: Optional[EmailStr]
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True
