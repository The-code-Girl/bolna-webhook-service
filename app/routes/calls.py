
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database import get_db
from app.models import Call
from app.schemas import CallResponse

router = APIRouter()


@router.get("/calls/{call_id}", response_model=CallResponse)
def get_call_status(
    call_id: str,
    db: Session = Depends(get_db)
):
    call = (
        db.query(Call)
        .filter(Call.call_id == call_id)
        .first()
    )

    if call is None:
        raise HTTPException(
            status_code=404,
            detail="Call not found"
        )

    return call
