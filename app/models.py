
from sqlalchemy import (
    Column,
    String,
    DateTime,
    Integer,
    func
)
from sqlalchemy.dialects.postgresql import JSONB

from app.database import Base


# Table 1: Stores all incoming webhook events
class CallEvent(Base):
    __tablename__ = "call_events"

    id = Column(Integer, primary_key=True, index=True)

    event_id = Column(String, unique=True, nullable=False, index=True)

    call_id = Column(String, nullable=False, index=True)

    status = Column(String, nullable=False)

    timestamp = Column(DateTime(timezone=True), nullable=False)

    event_metadata = Column("metadata", JSONB, default=dict)

    created_at = Column(
        DateTime(timezone=True),
        server_default=func.now()
    )


# Table 2: Stores the current state of each call
class Call(Base):
    __tablename__ = "calls"

    call_id = Column(String, primary_key=True)

    current_status = Column(String, nullable=False)

    last_event_timestamp = Column(
        DateTime(timezone=True),
        nullable=False
    )

    updated_at = Column(
        DateTime(timezone=True),
        server_default=func.now(),
        onupdate=func.now()
    )
