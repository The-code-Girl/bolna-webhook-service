
from fastapi.testclient import TestClient
from app.main import app
from app.database import SessionLocal
from app.models import Call, CallEvent

client = TestClient(app)


def test_older_event_does_not_overwrite_newer_status():
    call_id = "test_ordering_001"

    newer_event = {
        "event_id": "test_order_newer_001",
        "call_id": call_id,
        "status": "completed",
        "timestamp": "2024-01-15T10:30:00Z",
        "metadata": {}
    }

    older_event = {
        "event_id": "test_order_older_001",
        "call_id": call_id,
        "status": "in-progress",
        "timestamp": "2024-01-15T10:25:00Z",
        "metadata": {}
    }

    try:
        first_response = client.post("/webhooks/events", json=newer_event)
        second_response = client.post("/webhooks/events", json=older_event)
        status_response = client.get(f"/calls/{call_id}")

        assert first_response.status_code == 200
        assert second_response.status_code == 200
        assert status_response.status_code == 200
        assert status_response.json()["current_status"] == "completed"

    finally:
        db = SessionLocal()
        try:
            db.query(CallEvent).filter(
                CallEvent.call_id == call_id
            ).delete()
            db.query(Call).filter(
                Call.call_id == call_id
            ).delete()
            db.commit()
        finally:
            db.close()
