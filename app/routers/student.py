from fastapi import APIRouter, Depends, HTTPException
from sqlmodel import Session, select
from app.database import get_session
from app.models import student
from app.schemas.student import StudentCreate, StudentRead

router = APIRouter(prefix="/students", tags=["Students"])


@router.post("/", response_model=StudentRead)
def create_student(student: StudentCreate, session: Session = Depends(get_session)):
    db_student = Student.from_orm(student)
    session.add(db_student)
    session.commit()
    session.refresh(db_student)
    return db_student


@router.get("/", response_model=list[StudentRead])
def get_students(session: Session = Depends(get_session)):
    students = session.exec(select(Student)).all()
    return students
