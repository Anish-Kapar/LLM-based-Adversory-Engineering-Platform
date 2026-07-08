from datetime import datetime
from pydantic import BaseModel, ConfigDict


class RoundCreate(BaseModel):
    """What the client sends when creating a round. Kept minimal for Day 2 -
    detection/scoring fields aren't set yet since agents don't exist."""
    round_number: int
    red_action: str | None = None
    blue_action: str | None = None


class RoundOut(BaseModel):
    """What we send back. Separate from RoundCreate because a response
    includes server-generated fields (id, created_at) the client never sends."""
    id: int
    round_number: int
    red_action: str | None
    blue_action: str | None
    detected: bool | None
    response_time_ms: int | None
    score: float | None
    created_at: datetime

    # Lets Pydantic read straight from the SQLAlchemy ORM object
    # instead of requiring a dict.
    model_config = ConfigDict(from_attributes=True)
