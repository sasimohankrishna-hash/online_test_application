from fastapi import APIRouter, Depends
from sqlmodel import Session, select
from app.database import get_session
from app.models import score
from app.schemas.score import ScoreCreate, ScoreRead

router = APIRouter(prefix="/scores", tags=["Scores"])


@router.post("/", response_model=ScoreRead)
def create_score(score: ScoreCreate, session: Session = Depends(get_session)):
    db_score = Score.from_orm(score)
    session.add(db_score)
    session.commit()
    session.refresh(db_score)
    return db_score


@router.get("/", response_model=list[ScoreRead])
def get_scores(session: Session = Depends(get_session)):
    scores = session.exec(select(Score)).all()
    return scores
