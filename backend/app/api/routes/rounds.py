from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database import get_db
from app.models.round import Round
from app.schemas.round import RoundCreate, RoundOut

router = APIRouter(prefix="/api/rounds", tags=["rounds"])


@router.post("/", response_model=RoundOut)
def create_round(payload: RoundCreate, db: Session = Depends(get_db)):
    """
    Creates a round record. Right now this is just for testing the
    pipeline manually - once the orchestrator exists (Week 3), it will
    call this same logic internally instead of a human hitting the API.
    """
    round_obj = Round(**payload.model_dump())
    db.add(round_obj)
    db.commit()
    db.refresh(round_obj)  # pulls back the id and created_at that the DB generated
    return round_obj


@router.get("/", response_model=list[RoundOut])
def list_rounds(db: Session = Depends(get_db)):
    """Returns all rounds, most recent first - this is what the dashboard
    will poll/subscribe to once the frontend exists (Week 4)."""
    return db.query(Round).order_by(Round.id.desc()).all()
