from fastapi import FastAPI

from app.api import admin, webhooks
from app.config import settings


def create_app() -> FastAPI:
    app = FastAPI(
        title=settings.app_name,
        environment=settings.environment,
    )

    # Routers
    app.include_router(admin.router)
    app.include_router(webhooks.router)

    return app


app = create_app()
