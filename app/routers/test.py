from fastapi import APIRouter, Depends
from sqlmodel import Session, select
from app.database import get_session
from app.models import test
from app.schemas.test import TestCreate, TestRead

router = APIRouter(prefix="/tests", tags=["Tests"])


@router.post("/", response_model=TestRead)
def create_test(test: TestCreate, session: Session = Depends(get_session)):
    db_test = Test.from_orm(test)
    session.add(db_test)
    session.commit()
    session.refresh(db_test)
    return db_test


@router.get("/", response_model=list[TestRead])
def get_tests(session: Session = Depends(get_session)):
    tests = session.exec(select(Test)).all()
    return tests
