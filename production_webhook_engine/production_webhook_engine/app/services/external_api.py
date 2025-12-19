import httpx


class ExternalAPIClient:
    """
    Thin wrapper around downstream services.
    Separated for testability and retry control.
    """

    def __init__(self, base_url: str):
        self.base_url = base_url

    async def send(self, payload: dict) -> None:
        """
        Sends webhook payload to downstream service.
        Actual endpoint & error handling added later.
        """
        async with httpx.AsyncClient() as client:
            await client.post(self.base_url, json=payload)
