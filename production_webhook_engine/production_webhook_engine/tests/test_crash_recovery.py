import pytest

from app.services.external_api import ExternalAPIClient
from app.services.retry_manager import RetryManager
from app.services.webhook_handler import WebhookHandler


class FailingExternalAPIClient(ExternalAPIClient):
    async def send(self, payload: dict) -> None:
        raise RuntimeError("Downstream service crashed")


@pytest.mark.asyncio
async def test_crash_does_not_mark_success():
    """
    Simulates downstream crash.
    Ensures exception is propagated so retry logic can take over.
    """

    retry_manager = RetryManager(max_attempts=3)
    external_client = FailingExternalAPIClient(base_url="http://fail")

    handler = WebhookHandler(
        retry_manager=retry_manager,
        external_client=external_client,
    )

    with pytest.raises(RuntimeError):
        await handler.handle({"test": "payload"})
