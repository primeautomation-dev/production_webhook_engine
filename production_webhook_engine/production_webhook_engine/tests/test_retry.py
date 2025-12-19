from app.services.retry_manager import RetryManager


def test_should_retry_within_limit():
    manager = RetryManager(max_attempts=3)

    assert manager.should_retry(1) is True
    assert manager.should_retry(2) is True
    assert manager.should_retry(3) is False


def test_exponential_backoff():
    manager = RetryManager()

    delay_1 = manager.get_backoff_delay(1).total_seconds()
    delay_2 = manager.get_backoff_delay(2).total_seconds()

    assert delay_2 > delay_1
