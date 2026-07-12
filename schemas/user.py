from pydantic import BaseModel, EmailStr
from typing import Optional
from datetime import datetime

class UserCreate(BaseModel):
    email: str
    age: int
    is_active: Optional[bool] = True

class UserResponse(BaseModel):
    id: int
    email: str
    age: int
    is_active: bool
    created_at: datetime

    class Config:
        from_attributes = True