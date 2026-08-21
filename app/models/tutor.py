from typing import Optional
from sqlmodel import SQLModel, Field, Relationship


class Tutor(SQLModel, table=True):
    __tablename__ = "tutors"

    id: Optional[int] = Field(default=None, primary_key=True)

    # Foreign key linking to users table
    user_id: int = Field(foreign_key="users.id", nullable=False)

    # Additional tutor fields
    qualification: str
    experience_years: int

    # Relationship
    user: Optional["User"] = Relationship(back_populates="tutor")
