
from fastapi.testclient import TestClient
from app.main import app
from app.database import SessionLocal
from app.models import Call, CallEvent

client = TestClient(app)


def test_duplicate_event_is_ignored():
    payload = {
        "event_id": "test_duplicate_001",
        "call_id": "test_call_001",
        "status": "initiated",
        "timestamp": "2024-01-15T10:00:00Z",
        "metadata": {}
    }

    try:
        first_response = client.post("/webhooks/events", json=payload)
        second_response = client.post("/webhooks/events", json=payload)

        assert first_response.status_code == 200
        assert second_response.status_code == 200
        assert second_response.json()["message"] == "Duplicate event ignored"

    finally:
        db = SessionLocal()
        try:
            db.query(CallEvent).filter(
                CallEvent.event_id == payload["event_id"]
            ).delete()
            db.query(Call).filter(
                Call.call_id == payload["call_id"]
            ).delete()
            db.commit()
        finally:
            db.close()
