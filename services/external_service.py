from typing import Optional
import httpx
from core.exceptions import ExternalServiceUnavailableError, EntityNotFoundError

class ExternalVerificationService:
    """Non-blocking external API service client using httpx.AsyncClient."""

    def __init__(self, client: Optional[httpx.AsyncClient] = None):
        self.client = client or httpx.AsyncClient(timeout=5.0)

    async def verify_github_portfolio(self, username: str) -> dict:
        """
        Asynchronously checks a student's GitHub profile to verify
        public repositories, stars, and activity without blocking the server thread.
        """
        url = f"https://api.github.com/users/{username}"
        headers = {"User-Agent": "FastAPI-Placement-Verification/1.0"}

        try:
            response = await self.client.get(url, headers=headers)
            if response.status_code == 404:
                raise EntityNotFoundError(f"GitHub user '{username}' not found")
            if response.status_code != 200:
                raise ExternalServiceUnavailableError(
                    f"External GitHub API returned status code {response.status_code}"
                )

            data = response.json()
            return {
                "username": data.get("login"),
                "name": data.get("name"),
                "public_repos": data.get("public_repos", 0),
                "followers": data.get("followers", 0),
                "profile_url": data.get("html_url"),
                "verified": True
            }
        except httpx.RequestError as exc:
            raise ExternalServiceUnavailableError(f"Failed to communicate with external service: {exc}")
