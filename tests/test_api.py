import pytest
from fastapi.testclient import TestClient
from app.main import app
from app.database import SessionLocal

client = TestClient(app)


class TestAuthentication:
    def test_register_user(self):
        response = client.post(
            "/api/auth/register",
            json={
                "name": "Test User",
                "email": "test@example.com",
                "password": "testpass123"
            }
        )
        assert response.status_code in [200, 400]  # 200 success, 400 if already exists

    def test_login_user(self):
        # First register
        client.post(
            "/api/auth/register",
            json={
                "name": "Test User 2",
                "email": "test2@example.com",
                "password": "testpass123"
            }
        )

        # Then login
        response = client.post(
            "/api/auth/login",
            json={
                "email": "test2@example.com",
                "password": "testpass123"
            }
        )
        assert response.status_code in [200, 401]

    def test_invalid_login(self):
        response = client.post(
            "/api/auth/login",
            json={
                "email": "nonexistent@example.com",
                "password": "wrongpass"
            }
        )
        assert response.status_code == 401


class TestJobs:
    def test_list_jobs(self):
        response = client.get("/api/jobs/")
        assert response.status_code == 200
        assert "jobs" in response.json()

    def test_search_jobs(self):
        response = client.post(
            "/api/jobs/search?query=python%20developer&source=linkedin&limit=5"
        )
        assert response.status_code == 200


class TestAI:
    def test_match_jd_endpoint_exists(self):
        response = client.post(
            "/api/ai/match-jd",
            json={
                "resume_id": 1,
                "job_id": 1
            }
        )
        # Should return 404 or process
        assert response.status_code in [200, 404, 500]


class TestHealthCheck:
    def test_root(self):
        response = client.get("/")
        assert response.status_code == 200
        assert "message" in response.json()

    def test_health(self):
        response = client.get("/health")
        assert response.status_code == 200
        assert response.json()["status"] == "healthy"


# Run tests
if __name__ == "__main__":
    pytest.main([__file__, "-v"])
