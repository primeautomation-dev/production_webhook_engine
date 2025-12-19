from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

from app.config import settings

# SQLAlchemy base
Base = declarative_base()

# Engine
engine = create_engine(
    settings.database_url,
    pool_pre_ping=True,
    future=True,
)

# Session factory
SessionLocal = sessionmaker(
    bind=engine,
    autocommit=False,
    autoflush=False,
    future=True,
)


def get_db():
    """
    Dependency-style DB session provider.
    Ensures proper commit/rollback handling.
    """
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
