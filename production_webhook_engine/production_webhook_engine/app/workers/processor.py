import asyncio

from app.services.webhook_handler import WebhookHandler
from app.utils.observability import get_logger

logger = get_logger(__name__)


class WebhookProcessor:
    """
    Background worker responsible for processing webhook jobs.
    Runs independently from API layer.
    """

    def __init__(self, handler: WebhookHandler):
        self.handler = handler

    async def process(self, payload: dict) -> None:
        logger.info("Processing webhook")
        await self.handler.handle(payload)

    async def run(self) -> None:
        """
        Main worker loop.
        Queue integration will be added later.
        """
        while True:
            await asyncio.sleep(1)
