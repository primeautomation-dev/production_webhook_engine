from fastapi import APIRouter

router = APIRouter(prefix="/admin", tags=["admin"])


@router.get("/health")
async def health_check():
    """
    Liveness / readiness probe.
    Used by load balancers and orchestrators.
    """
    return {"status": "ok"}


@router.get("/metrics")
async def metrics():
    """
    Placeholder for metrics endpoint.
    Prometheus / OpenTelemetry can be plugged later.
    """
    return {"metrics": "not_implemented"}


@router.get("/webhooks")
async def list_webhooks():
    """
    Admin-only endpoint to inspect received webhooks.
    Implementation comes later.
    """
    return {"items": []}
