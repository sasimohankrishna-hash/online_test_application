from typing import Optional, List
from sqlmodel import SQLModel, Field, Relationship


class Test(SQLModel, table=True):
    __tablename__ = "tests"

    id: Optional[int] = Field(default=None, primary_key=True)
    title: str
    description: Optional[str] = None
    tutor_id: int = Field(foreign_key="tutors.id")

    tutor: Optional["Tutor"] = Relationship(back_populates="tests")
    scores: List["Score"] = Relationship(back_populates="test")
