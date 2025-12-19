import pytest
from fastapi.testclient import TestClient

from app.main import create_app
from app.database import Base, engine


@pytest.fixture(scope="session", autouse=True)
def setup_database():
    """
    Creates and drops tables for test session.
    """
    Base.metadata.create_all(bind=engine)
    yield
    Base.metadata.drop_all(bind=engine)


@pytest.fixture
def client():
    """
    FastAPI test client.
    """
    app = create_app()
    with TestClient(app) as c:
        yield c
