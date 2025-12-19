from app.database import SessionLocal
from app.models import WebhookEvent


def seed() -> None:
    """
    Seeds database with sample webhook events.
    Used for local testing and development only.
    """

    db = SessionLocal()
    try:
        event = WebhookEvent(
            source="test_source",
            payload={"example": "data"},
        )
        db.add(event)
        db.commit()
    finally:
        db.close()


if __name__ == "__main__":
    seed()
