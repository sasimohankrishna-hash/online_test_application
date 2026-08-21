from typing import Optional
from sqlmodel import SQLModel


class TutorBase(SQLModel):
    qualification: str
    experience_years: int


class TutorCreate(TutorBase):
    user_id: int


class TutorRead(TutorBase):
    id: int
    user_id: int

    class Config:
        from_attributes = True
