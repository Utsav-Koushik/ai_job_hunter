import pytest
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from app.database import Base, get_db
from app.main import app
from app.auth.models import User
from app.jobs.models import Job, JobApplication
from app.applications.models import ApplicationTracker
from app.analytics.models import JobSearchStats

@pytest.fixture(scope="function")
def test_db():
    from sqlalchemy.pool import StaticPool
    engine = create_engine("sqlite:///:memory:", connect_args={"check_same_thread": False}, poolclass=StaticPool)
    Base.metadata.create_all(bind=engine)
    TestingSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
    
    def override_get_db():
        try:
            db = TestingSessionLocal()
            yield db
        finally:
            db.close()
    
    app.dependency_overrides[get_db] = override_get_db
    yield TestingSessionLocal()
    app.dependency_overrides.clear()

@pytest.fixture(scope="function")
def client(test_db):
    from fastapi.testclient import TestClient
    return TestClient(app)
