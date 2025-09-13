from typing import Optional
from pydantic import BaseModel, EmailStr

class UserCreate(BaseModel):
    email: EmailStr
    username: str
    password: str

class UserRead(BaseModel):
    id: str
    email: EmailStr
    username: str
    display_name: Optional[str] = ""

    class Config:
        from_attributes = True

class UserUpdate(BaseModel):
    display_name: Optional[str] = None

class Token(BaseModel):
    access_token: str
    token_type: str = "bearer"
