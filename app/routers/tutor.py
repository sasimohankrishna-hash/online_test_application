from fastapi import APIRouter, Depends, HTTPException
from sqlmodel import Session, select
from app.database import get_session
from app.models.tutor import Tutor
from app.models.user import User
from app.schemas.tutor import TutorCreate, TutorRead

router = APIRouter(prefix="/tutors", tags=["Tutors"])


# ✅ Create Tutor
@router.post("/", response_model=TutorRead)
def create_tutor(tutor: TutorCreate, session: Session = Depends(get_session)):

    # Check if user exists
    user = session.get(User, tutor.user_id)
    if not user:
        raise HTTPException(status_code=404, detail="User not found")

    # Optional: check role
    if user.role != "tutor":
        raise HTTPException(status_code=400, detail="User role must be tutor")

    db_tutor = Tutor(**tutor.model_dump())

    session.add(db_tutor)
    session.commit()
    session.refresh(db_tutor)

    return db_tutor


# ✅ Get All Tutors
@router.get("/", response_model=list[TutorRead])
def get_all_tutors(session: Session = Depends(get_session)):
    tutors = session.exec(select(Tutor)).all()
    return tutors
