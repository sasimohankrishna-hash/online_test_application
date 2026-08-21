from typing import Optional
from sqlmodel import SQLModel


class TestBase(SQLModel):
    title: str
    description: Optional[str] = None
    tutor_id: int


class TestCreate(TestBase):
    pass


class TestRead(TestBase):
    id: int

    class Config:
        from_attributes = True
