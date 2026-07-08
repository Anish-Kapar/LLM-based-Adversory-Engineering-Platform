from datetime import datetime, timezone

from sqlalchemy import Column, Integer, String, Boolean, Float, DateTime

from app.database import Base


class Round(Base):
    """
    One row = one Red-attack / Blue-response exchange.
    This is intentionally simple for now (Day 2) - just enough fields to
    prove the pipeline works end to end. Orchestrator/scoring fields
    (detected, response_time_ms, score) will actually get populated once
    the Red and Blue agents exist (Week 2).
    """

    __tablename__ = "rounds"

    id = Column(Integer, primary_key=True, index=True)
    round_number = Column(Integer, nullable=False)

    red_action = Column(String, nullable=True)     # what the Red agent attempted
    blue_action = Column(String, nullable=True)    # what the Blue agent reported

    detected = Column(Boolean, nullable=True)       # did Blue correctly catch it?
    response_time_ms = Column(Integer, nullable=True)
    score = Column(Float, nullable=True)

    created_at = Column(DateTime, default=lambda: datetime.now(timezone.utc))
