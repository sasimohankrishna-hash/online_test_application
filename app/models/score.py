from typing import Optional
from sqlmodel import SQLModel, Field, Relationship

from app.models.test import Test


class Score(SQLModel, table=True):
    __tablename__ = "scores"

    id: Optional[int] = Field(default=None, primary_key=True)
    student_id: int = Field(foreign_key="students.id")
    test_id: int = Field(foreign_key="tests.id")
    marks: int

    
    student: Optional["Student"] = Relationship(back_populates="scores")
    test: Optional["Test"] = Relationship(back_populates="scores")
