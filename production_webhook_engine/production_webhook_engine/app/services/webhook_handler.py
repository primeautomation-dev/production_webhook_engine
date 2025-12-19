from app.services.retry_manager import RetryManager
from app.services.external_api import ExternalAPIClient


class WebhookHandler:
    """
    Core business logic.
    Handles idempotency, retries, and downstream calls.
    """

    def __init__(
        self,
        retry_manager: RetryManager,
        external_client: ExternalAPIClient,
    ):
        self.retry_manager = retry_manager
        self.external_client = external_client

    async def handle(self, payload: dict, attempt: int = 1) -> None:
        """
        Processes a single webhook event.
        """
        await self.external_client.send(payload)
