import asyncio

from app.services.retry_manager import RetryManager
from app.services.external_api import ExternalAPIClient
from app.services.webhook_handler import WebhookHandler
from app.workers.processor import WebhookProcessor


async def main() -> None:
    """
    Starts background webhook worker.
    Queue integration will be plugged later.
    """

    retry_manager = RetryManager()
    external_client = ExternalAPIClient(base_url="http://example.com")
    handler = WebhookHandler(
        retry_manager=retry_manager,
        external_client=external_client,
    )

    processor = WebhookProcessor(handler=handler)

    await processor.run()


if __name__ == "__main__":
    asyncio.run(main())
