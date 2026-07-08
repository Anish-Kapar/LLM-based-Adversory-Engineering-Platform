from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database import get_db
from app.models.round import Round
from app.schemas.round import RoundCreate, RoundOut

router = APIRouter(prefix="/api/rounds", tags=["rounds"])


@router.post("/", response_model=RoundOut)
def create_round(payload: RoundCreate, db: Session = Depends(get_db)):
    round_obj = Round(**payload.model_dump())
    db.add(round_obj)
    db.commit()
    db.refresh(round_obj)
    return round_obj


@router.get("/", response_model=list[RoundOut])
def list_rounds(db: Session = Depends(get_db)):
    return db.query(Round).order_by(Round.id.desc()).all()