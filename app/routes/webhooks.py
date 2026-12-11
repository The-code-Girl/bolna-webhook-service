
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database import get_db
from app.schemas import WebhookEvent, WebhookResponse
from app.crud import process_webhook_event

router = APIRouter()


@router.post("/webhooks/events", response_model=WebhookResponse)
def receive_webhook(
    event: WebhookEvent,
    db: Session = Depends(get_db)
):
    try:
        result = process_webhook_event(db, event)

        return result

    except Exception as error:
        db.rollback()
        raise HTTPException(
            status_code=500,
            detail="Failed to process webhook event"
        ) from error
