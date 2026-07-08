from datetime import datetime, timezone

from sqlalchemy import Column, Integer, String, Boolean, Float, DateTime

from app.database import Base


class Round(Base):
    __tablename__ = "rounds"

    id = Column(Integer, primary_key=True, index=True)
    round_number = Column(Integer, nullable=False)

    red_action = Column(String, nullable=True)
    blue_action = Column(String, nullable=True)

    detected = Column(Boolean, nullable=True)
    response_time_ms = Column(Integer, nullable=True)
    score = Column(Float, nullable=True)

    created_at = Column(DateTime, default=lambda: datetime.now(timezone.utc))