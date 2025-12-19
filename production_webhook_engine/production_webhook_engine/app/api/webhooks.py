from fastapi import APIRouter, Header, HTTPException

router = APIRouter(prefix="/webhooks", tags=["webhooks"])


@router.post("/")
async def receive_webhook(
    payload: dict,
    idempotency_key: str | None = Header(default=None, alias="Idempotency-Key"),
):
    """
    Entry point for incoming webhooks.
    - Validates request
    - Extracts idempotency key
    - Enqueues for async processing (later)
    """

    if not idempotency_key:
        raise HTTPException(
            status_code=400,
            detail="Missing Idempotency-Key header",
        )

    # Actual processing will be delegated to worker layer later
    return {
        "status": "accepted",
        "idempotency_key": idempotency_key,
    }
