import os
from pydantic import BaseModel, Field

class Settings(BaseModel):
    app_name: str = "Placement Predictor & Verification API"
    app_version: str = "1.1.0"
    debug: bool = Field(default=False)
    api_prefix: str = "/api/v1"
    
    # Model configuration
    model_path: str = "model.pkl"
    
    # External service configuration (e.g. GitHub API or simulated College Accreditation API)
    external_service_url: str = Field(
        default="https://api.github.com",
        description="External service endpoint for portfolio/credentials verification"
    )
    external_service_timeout: float = 5.0
    
    # CORS settings
    allowed_origins: list[str] = ["*"]
    allowed_methods: list[str] = ["*"]
    allowed_headers: list[str] = ["*"]

settings = Settings()
