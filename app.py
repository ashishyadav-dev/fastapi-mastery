import os
import pickle
from contextlib import asynccontextmanager
from typing import Annotated, Optional

import pandas as pd
from fastapi import FastAPI, Depends, Path, Query, status

from core.config import settings
from core.exceptions import register_exception_handlers
from core.middleware import setup_middleware
from dependencies.deps import (
    get_external_service,
    get_model,
    verify_client_token,
)
from schemas.common import HealthResponse, MessageResponse
from schemas.placement import (
    PlacementPredictionRequest,
    PlacementPredictionResponse,
    PortfolioVerificationResponse,
)
from services.external_service import ExternalVerificationService


@asynccontextmanager
async def lifespan(app: FastAPI):
    """
    Lifespan context manager: handles startup and shutdown tasks.
    Replaces deprecated @app.on_event('startup') and @app.on_event('shutdown').
    """
    # Startup: Load the machine learning model once into application state
    if os.path.exists(settings.model_path):
        with open(settings.model_path, "rb") as f:
            app.state.model = pickle.load(f)
    else:
        app.state.model = None

    yield

    # Shutdown: Clean up resources if necessary
    app.state.model = None


# Initialize FastAPI application with OpenAPI metadata
app = FastAPI(
    title=settings.app_name,
    version=settings.app_version,
    description="Production-grade API demonstrating Pydantic v2 validation, "
                "Dependency Injection, non-blocking external services, and automated testing.",
    lifespan=lifespan,
    docs_url="/docs",
    redoc_url="/redoc",
)

# 1. Setup middleware (CORS + Process Time tracking)
setup_middleware(app)

# 2. Register global exception handlers
register_exception_handlers(app)


# -----------------------------------------------------------------------------
# Endpoints
# -----------------------------------------------------------------------------

@app.get(
    "/",
    response_model=MessageResponse,
    status_code=status.HTTP_200_OK,
    tags=["System"],
    summary="API Root Welcome",
    description="Returns a welcome message confirming the API service is active."
)
async def home():
    return {"message": "Campus Placement Predictor & Verification API is active."}


@app.get(
    "/health",
    response_model=HealthResponse,
    status_code=status.HTTP_200_OK,
    tags=["System"],
    summary="Health Check",
    description="Returns server status, current version, and model load state."
)
async def health_check(
    model: Annotated[object, Depends(get_model)]
):
    return {
        "status": "Ok",
        "version": settings.app_version,
        "model_loaded": model is not None,
    }


@app.post(
    "/predict",
    response_model=PlacementPredictionResponse,
    status_code=status.HTTP_200_OK,
    tags=["Predictions"],
    summary="Predict Student Placement",
    description="Predicts placement status and probability based on academic metrics, "
                "college tier detection, and optional external GitHub portfolio verification."
)
async def predict_placement(
    data: PlacementPredictionRequest,
    model: Annotated[object, Depends(get_model)],
    external_service: Annotated[ExternalVerificationService, Depends(get_external_service)],
    _token: Annotated[Optional[str], Depends(verify_client_token)] = None,
):
    # Non-blocking external call if GitHub portfolio username is provided
    portfolio_details = None
    if data.github_username:
        raw_portfolio = await external_service.verify_github_portfolio(data.github_username)
        portfolio_details = PortfolioVerificationResponse(**raw_portfolio)

    # Prepare DataFrame for scikit-learn model inference
    input_df = pd.DataFrame([{
        "college_tier": data.tier,
        "cgpa": data.cgpa,
        "internships": data.internships,
        "projects": data.projects,
        "coding_score": data.coding_score,
        "communication_score": data.communication_score,
        "backlogs": data.backlogs,
    }])

    # Execute ML inference
    prediction = int(model.predict(input_df)[0])
    probability = float(model.predict_proba(input_df)[0][1])

    return {
        "college_detected_tier": f"Tier {data.tier}",
        "placement_status": "Placed" if prediction == 1 else "Not Placed",
        "placement_probability": f"{round(probability * 100, 2)}%",
        "portfolio_details": portfolio_details,
    }


@app.get(
    "/verify-portfolio/{username}",
    response_model=PortfolioVerificationResponse,
    status_code=status.HTTP_200_OK,
    tags=["External Verification"],
    summary="Non-blocking External Portfolio Verification",
    description="Asynchronously queries an external API (GitHub) to verify a student's public repositories and profile."
)
async def verify_portfolio(
    username: Annotated[str, Path(..., description="GitHub username of the candidate", examples=["octocat"])],
    external_service: Annotated[ExternalVerificationService, Depends(get_external_service)],
):
    verification_data = await external_service.verify_github_portfolio(username)
    return verification_data
