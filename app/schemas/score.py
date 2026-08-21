from sqlmodel import SQLModel


class ScoreBase(SQLModel):
    student_id: int
    test_id: int
    marks: int


class ScoreCreate(ScoreBase):
    pass


class ScoreRead(ScoreBase):
    id: int

    class Config:
        from_attributes = True
