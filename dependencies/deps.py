from typing import Annotated, AsyncGenerator, Optional
import httpx
from fastapi import Depends, Header, Request, status, HTTPException
from core.config import settings, Settings
from services.external_service import ExternalVerificationService

def get_settings() -> Settings:
    """Dependency provider for application settings."""
    return settings

async def get_http_client() -> AsyncGenerator[httpx.AsyncClient, None]:
    """Dependency provider for shared non-blocking httpx AsyncClient."""
    async with httpx.AsyncClient(timeout=settings.external_service_timeout) as client:
        yield client

def get_external_service(
    client: Annotated[httpx.AsyncClient, Depends(get_http_client)]
) -> ExternalVerificationService:
    """Dependency provider injecting ExternalVerificationService."""
    return ExternalVerificationService(client=client)

def get_model(request: Request):
    """Dependency provider retrieving the ML model from FastAPI lifespan state."""
    model = getattr(request.app.state, "model", None)
    if model is None:
        raise HTTPException(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
            detail="Machine learning model is not initialized or ready."
        )
    return model

def verify_client_token(x_api_token: Annotated[Optional[str], Header(description="Optional client access token")] = None):
    """Optional dependency demonstrating header inspection and validation."""
    if x_api_token and x_api_token.lower() == "blocked":
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Client token has been revoked."
        )
    return x_api_token
