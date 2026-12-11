
from sqlalchemy.orm import Session
from sqlalchemy.dialects.postgresql import insert

from app.models import CallEvent, Call


def process_webhook_event(db: Session, event):
    # Step 1: Insert event, ignoring duplicate event IDs
    statement = (
        insert(CallEvent)
        .values(
            event_id=event.event_id,
            call_id=event.call_id,
            status=event.status,
            timestamp=event.timestamp,
            event_metadata=event.metadata
        )
        .on_conflict_do_nothing(
            index_elements=["event_id"]
        )
        .returning(CallEvent.event_id)
    )

    inserted_event = db.execute(statement).scalar_one_or_none()

    # Step 2: If event already exists, ignore it
    if inserted_event is None:
        db.rollback()

        existing_event = (
            db.query(CallEvent)
            .filter(CallEvent.event_id == event.event_id)
            .first()
        )

        existing_call = (
            db.query(Call)
            .filter(Call.call_id == existing_event.call_id)
            .first()
        )

        return {
            "message": "Duplicate event ignored",
            "call_id": existing_call.call_id,
            "current_status": existing_call.current_status
        }

    # Step 3: Lock the call row to handle concurrent events
    call = (
        db.query(Call)
        .filter(Call.call_id == event.call_id)
        .with_for_update()
        .first()
    )

    # Step 4: Create a call record if this is the first event
    if call is None:
        call = Call(
            call_id=event.call_id,
            current_status=event.status,
            last_event_timestamp=event.timestamp
        )
        db.add(call)

    # Step 5: Update only if incoming event is newer
    elif event.timestamp > call.last_event_timestamp:
        call.current_status = event.status
        call.last_event_timestamp = event.timestamp

    # Step 6: Commit event and call state together
    db.commit()
    db.refresh(call)

    return {
        "message": "Event processed successfully",
        "call_id": call.call_id,
        "current_status": call.current_status
    }
