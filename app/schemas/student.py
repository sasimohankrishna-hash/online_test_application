from typing import Optional
from sqlmodel import SQLModel


class StudentBase(SQLModel):
    user_id: int


class StudentCreate(StudentBase):
    pass


class StudentRead(StudentBase):
    id: int

    class Config:
        from_attributes = True
