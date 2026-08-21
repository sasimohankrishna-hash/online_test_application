from typing import Optional
from sqlmodel import SQLModel


# -----------------------------
# Base Schema
# -----------------------------
class UserBase(SQLModel):
    username: str
    email: str
    role: str


# -----------------------------
# Create Schema
# -----------------------------
class UserCreate(UserBase):
    password: str


# -----------------------------
# Update Schema
# -----------------------------
class UserUpdate(SQLModel):
    username: Optional[str] = None
    email: Optional[str] = None
    password: Optional[str] = None
    role: Optional[str] = None


# -----------------------------
# Read Schema
# -----------------------------
class UserRead(UserBase):
    id: int

    model_config = {
        "from_attributes": True
    }
