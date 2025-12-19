import asyncio

from app.services.retry_manager import RetryManager
from app.utils.observability import get_logger

logger = get_logger(__name__)


class RetryWorker:
    """
    Handles retry scheduling and delayed execution.
    """

    def __init__(self, retry_manager: RetryManager):
        self.retry_manager = retry_manager

    async def schedule(self, payload: dict, attempt: int) -> None:
        delay = self.retry_manager.get_backoff_delay(attempt)
        logger.info(f"Retry scheduled in {delay.total_seconds()} seconds")
        await asyncio.sleep(delay.total_seconds())
