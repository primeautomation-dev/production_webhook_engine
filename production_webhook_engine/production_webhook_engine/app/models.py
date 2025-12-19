from sqlalchemy import (
    Column,
    Integer,
    String,
    DateTime,
    JSON,
    UniqueConstraint,
    func,
)

from app.database import Base


class WebhookEvent(Base):
    """
    Stores received webhook events.
    Used for auditing and retry coordination.
    """

    __tablename__ = "webhook_events"

    id = Column(Integer, primary_key=True, index=True)
    source = Column(String, nullable=False)
    payload = Column(JSON, nullable=False)

    created_at = Column(DateTime(timezone=True), server_default=func.now())


class IdempotencyKey(Base):
    """
    Guarantees exactly-once processing.
    Unique constraint prevents duplicate effects.
    """

    __tablename__ = "idempotency_keys"

    id = Column(Integer, primary_key=True)
    key = Column(String, nullable=False)
    webhook_event_id = Column(Integer, nullable=False)

    created_at = Column(DateTime(timezone=True), server_default=func.now())

    __table_args__ = (
        UniqueConstraint("key", name="uq_idempotency_key"),
    )


class WebhookAttempt(Base):
    """
    Tracks delivery attempts and retry state.
    """

    __tablename__ = "webhook_attempts"

    id = Column(Integer, primary_key=True)
    webhook_event_id = Column(Integer, nullable=False)

    attempt_number = Column(Integer, nullable=False)
    status = Column(String, nullable=False)

    created_at = Column(DateTime(timezone=True), server_default=func.now())
