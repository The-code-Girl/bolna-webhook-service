
from datetime import datetime, timezone
from typing import Any

from pydantic import BaseModel, ConfigDict, Field, field_validator


# Allowed call statuses
VALID_STATUSES = {
    "initiated",
    "ringing",
    "in-progress",
    "completed",
    "failed"
}


# Schema for incoming webhook events
class WebhookEvent(BaseModel):
    event_id: str = Field(min_length=1)
    call_id: str = Field(min_length=1)
    status: str
    timestamp: datetime
    metadata: dict[str, Any] = Field(default_factory=dict)

    @field_validator("status")
    @classmethod
    def validate_status(cls, value):
        if value not in VALID_STATUSES:
            raise ValueError("Invalid call status")
        return value

    @field_validator("timestamp")
    @classmethod
    def validate_timestamp(cls, value):
        if value.tzinfo is None or value.utcoffset() is None:
            raise ValueError("Timestamp must include timezone information")
        return value.astimezone(timezone.utc)


# Schema for webhook response
class WebhookResponse(BaseModel):
    message: str
    call_id: str
    current_status: str


# Schema for call status response
class CallResponse(BaseModel):
    call_id: str
    current_status: str
    last_event_timestamp: datetime

    model_config = ConfigDict(from_attributes=True)
