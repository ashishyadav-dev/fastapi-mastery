import pickle
import pandas as pd
from fastapi import FastAPI
from typing import Annotated
from pydantic import Field, BaseModel, computed_field
from colleges import get_college_tier

app = FastAPI(title="Campus Placement Predictor")
MODEL_VERSION = "1.0.0"
with open("model.pkl", "rb") as f:
    model = pickle.load(f)

class UserInput(BaseModel):
    college_name: Annotated[str, Field(..., description="College name", examples=['IIT Bombay'])]
    cgpa: Annotated[float, Field(..., ge=0, le=10, examples=[9.0])]
    internships: int = Field(..., ge=0, examples=[1])
    projects: int = Field(..., ge=0, examples=[3])
    coding_score: float = Field(..., ge=0.0, le=100.0, examples=[85.0])
    communication_score: float = Field(..., ge=0.0, le=100.0, examples=[78.0])
    backlogs: int = Field(default=0, ge=0, examples=[0])

    @computed_field
    @property
    def tier(self) -> int:
        return get_college_tier(self.college_name)
@app.get('/')
def home():
    return {'message':"this is a placement probability checker api"}

@app.get("/health")
def health_check():
    return {
        "status":"Ok",
        "version":MODEL_VERSION,
        "model_loaded":model is not None 
    }
@app.post('/predict')
def predict_placement(data: UserInput):
    input_df = pd.DataFrame([{
        'college_tier': data.tier,
        'cgpa': data.cgpa,
        'internships': data.internships,
        'projects': data.projects,
        'coding_score': data.coding_score,
        'communication_score': data.communication_score,
        'backlogs': data.backlogs
    }])

    prediction = int(model.predict(input_df)[0])
    probability = float(model.predict_proba(input_df)[0][1])

    return {
        "college_detected_tier": f"Tier {data.tier}",
        "placement_status": "Placed" if prediction == 1 else "Not Placed",
        "placement_probability": f"{round(probability * 100, 2)}%"
    }