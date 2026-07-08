from datetime import datetime
from pydantic import BaseModel, ConfigDict


class RoundCreate(BaseModel):
    round_number: int
    red_action: str | None = None
    blue_action: str | None = None


class RoundOut(BaseModel):
    id: int
    round_number: int
    red_action: str | None
    blue_action: str | None
    detected: bool | None
    response_time_ms: int | None
    score: float | None
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)