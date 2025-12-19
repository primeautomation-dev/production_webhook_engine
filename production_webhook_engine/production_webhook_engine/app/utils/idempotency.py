from typing import Set


class IdempotencyStore:
    """
    In-memory placeholder.
    Will be backed by DB with unique constraint later.
    """

    def __init__(self):
        self._seen_keys: Set[str] = set()

    def exists(self, key: str) -> bool:
        return key in self._seen_keys

    def record(self, key: str) -> None:
        self._seen_keys.add(key)
