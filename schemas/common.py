from pydantic import BaseModel, Field

class HealthResponse(BaseModel):
    status: str = Field(..., examples=["Ok"])
    version: str = Field(..., examples=["1.1.0"])
    model_loaded: bool = Field(..., examples=[True])

class MessageResponse(BaseModel):
    message: str = Field(..., examples=["Operation successful"])

class ErrorResponse(BaseModel):
    success: bool = False
    error_code: str
    message: str
    path: str
