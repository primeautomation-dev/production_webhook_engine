from datetime import datetime
from pydantic import BaseModel, Field


# ---------
# Requests
# ---------

class WebhookIn(BaseModel):
    source: str = Field(..., example="stripe")
    payload: dict


# ----------
# Responses
# ----------

class WebhookAccepted(BaseModel):
    status: str = "accepted"
    idempotency_key: str


class WebhookEventOut(BaseModel):
    id: int
    source: str
    payload: dict
    created_at: datetime

    class Config:
        orm_mode = True


class HealthResponse(BaseModel):
    status: str


class ErrorResponse(BaseModel):
    detail: str
