from typing import Optional, List
from sqlmodel import SQLModel, Field, Relationship


class Student(SQLModel, table=True):
    __tablename__ = "students"

    id: Optional[int] = Field(default=None, primary_key=True)
    user_id: int = Field(foreign_key="users.id", unique=True)

    
    user: Optional["User"] = Relationship(back_populates="student")
    scores: List["Score"] = Relationship(back_populates="student")
