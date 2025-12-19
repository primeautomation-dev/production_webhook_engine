from datetime import timedelta


class RetryManager:
    """
    Central place for retry strategy.
    Controls backoff, max attempts, and DLQ logic.
    """

    def __init__(self, max_attempts: int = 5):
        self.max_attempts = max_attempts

    def should_retry(self, attempt: int) -> bool:
        return attempt < self.max_attempts

    def get_backoff_delay(self, attempt: int) -> timedelta:
        """
        Exponential backoff strategy.
        """
        return timedelta(seconds=2 ** attempt)
