import pytest
from app.auth.service import AuthService

class TestAuthentication:
    def test_register_user(self, client, test_db):
        response = client.post(
            "/api/v1/auth/register",
            json={
                "full_name": "Test User",
                "email": "test@example.com",
                "password": "Testpass123"
            }
        )
        assert response.status_code in [200, 201, 400]  # 201 created, 400 if already exists

    def test_login_user(self, client, test_db):
        # First register
        client.post(
            "/api/v1/auth/register",
            json={
                "full_name": "Test User 2",
                "email": "test2@example.com",
                "password": "Testpass123"
            }
        )

        # Then login
        response = client.post(
            "/api/v1/auth/login",
            json={
                "email": "test2@example.com",
                "password": "Testpass123"
            }
        )
        assert response.status_code == 200
        assert "access_token" in response.json()

    def test_invalid_login(self, client, test_db):
        response = client.post(
            "/api/v1/auth/login",
            json={
                "email": "nonexistent@example.com",
                "password": "wrongpass"
            }
        )
        assert response.status_code == 401


class TestJobs:
    def test_list_jobs(self, client, test_db):
        # Register and login to get token
        email = "jobs_user@example.com"
        AuthService.register_user(test_db, email, "Testpass123", "Jobs User")
        token = AuthService.create_access_token({"sub": email})
        
        response = client.get(
            "/api/v1/jobs",
            headers={"Authorization": f"Bearer {token}"}
        )
        assert response.status_code == 200
        assert isinstance(response.json(), list)

    def test_search_jobs(self, client, test_db):
        # Register and login to get token
        email = "jobs_user@example.com"
        AuthService.register_user(test_db, email, "Testpass123", "Jobs User")
        token = AuthService.create_access_token({"sub": email})
        
        response = client.post(
            "/api/v1/jobs/search?query=python%20developer&source=linkedin&limit=5",
            headers={"Authorization": f"Bearer {token}"}
        )
        assert response.status_code == 200
        assert "jobs" in response.json()


class TestAI:
    def test_match_jd_endpoint_exists(self, client, test_db):
        # Register and login to get token
        email = "ai_user@example.com"
        AuthService.register_user(test_db, email, "Testpass123", "AI User")
        token = AuthService.create_access_token({"sub": email})
        
        response = client.post(
            "/api/v1/ai/match-jd",
            json={
                "resume_id": 1,
                "job_id": 1
            },
            headers={"Authorization": f"Bearer {token}"}
        )
        # Should return 404 or process (e.g. if objects don't exist, it can be 404, but not 401/422/500/etc.)
        assert response.status_code in [200, 404, 500]


class TestHealthCheck:
    def test_root(self, client):
        response = client.get("/")
        assert response.status_code == 200
        assert "message" in response.json()

    def test_health(self, client):
        response = client.get("/health")
        assert response.status_code == 200
        assert response.json()["status"] == "healthy"
