from pydantic import BaseModel, EmailStr
from typing import Optional
 
 
class UserCreate(BaseModel):
    name: str
    email: EmailStr
    role: str
    password: str
 
 
class UserUpdate(BaseModel):
    name: Optional[str] = None
    role: Optional[str] = None
    is_active: Optional[bool] = None
 
 
class UserResponse(BaseModel):
    id: int
    name: str
    email: EmailStr
    role: str
    is_active: bool
 
    class Config:
        from_attributes = True  # Pydantic v2 — allows reading from ORM models