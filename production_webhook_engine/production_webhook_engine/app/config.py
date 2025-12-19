from pydantic import BaseSettings, Field


class Settings(BaseSettings):
    """
    Application configuration.
    All values are loaded from environment variables.
    """

    app_name: str = Field(default="production_webhook_engine")
    environment: str = Field(default="local")

    database_url: str = Field(..., env="DATABASE_URL")

    max_retry_attempts: int = Field(default=5)
    worker_poll_interval: float = Field(default=1.0)

    class Config:
        env_file = ".env"
        case_sensitive = True


settings = Settings()
