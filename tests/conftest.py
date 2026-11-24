import pytest
from fastapi.testclient import TestClient
from app import app
from dependencies.deps import get_external_service
from services.external_service import ExternalVerificationService
from core.exceptions import EntityNotFoundError

class MockExternalService(ExternalVerificationService):
    """Mock external verification service to run deterministic tests without internet."""
    async def verify_github_portfolio(self, username: str) -> dict:
        if username == "nonexistent_user_12345":
            raise EntityNotFoundError(f"GitHub user '{username}' not found")
        return {
            "username": username,
            "name": f"Test User {username.capitalize()}",
            "public_repos": 14,
            "followers": 42,
            "profile_url": f"https://github.com/{username}",
            "verified": True
        }

@pytest.fixture(scope="session")
def client():
    # Override external service dependency with Mock during tests
    app.dependency_overrides[get_external_service] = lambda: MockExternalService()
    with TestClient(app) as test_client:
        yield test_client
    app.dependency_overrides.clear()
