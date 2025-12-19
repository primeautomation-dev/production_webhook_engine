from app.utils.idempotency import IdempotencyStore


def test_idempotency_prevents_duplicates():
    store = IdempotencyStore()

    key = "same-key"

    assert store.exists(key) is False

    store.record(key)

    assert store.exists(key) is True
