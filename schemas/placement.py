from typing import Annotated, Optional
from pydantic import BaseModel, Field, computed_field
from colleges import get_college_tier

class PortfolioVerificationResponse(BaseModel):
    username: str
    name: Optional[str] = None
    public_repos: int
    followers: int
    profile_url: str
    verified: bool = True

class PlacementPredictionRequest(BaseModel):
    college_name: Annotated[str, Field(..., description="College or university name", examples=["IIT Bombay", "VIT Vellore"])]
    cgpa: Annotated[float, Field(..., ge=0.0, le=10.0, description="Cumulative GPA (0-10)", examples=[8.5])]
    internships: Annotated[int, Field(..., ge=0, description="Number of completed internships", examples=[1])]
    projects: Annotated[int, Field(..., ge=0, description="Number of completed technical projects", examples=[3])]
    coding_score: Annotated[float, Field(..., ge=0.0, le=100.0, description="Score in coding assessments (0-100)", examples=[85.0])]
    communication_score: Annotated[float, Field(..., ge=0.0, le=100.0, description="Communication test score (0-100)", examples=[78.0])]
    backlogs: Annotated[int, Field(default=0, ge=0, description="Active backlog count", examples=[0])]
    github_username: Annotated[Optional[str], Field(default=None, description="Optional GitHub username for live portfolio verification", examples=["torvalds"])]

    @computed_field
    @property
    def tier(self) -> int:
        return get_college_tier(self.college_name)

class PlacementPredictionResponse(BaseModel):
    college_detected_tier: str = Field(..., examples=["Tier 1"])
    placement_status: str = Field(..., examples=["Placed"])
    placement_probability: str = Field(..., examples=["87.5%"])
    portfolio_details: Optional[PortfolioVerificationResponse] = Field(default=None, description="External verification details if requested")
