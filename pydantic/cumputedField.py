from typing import Annotated, Dict, List, Optional
from pydantic import BaseModel,field_validator, model_validator,computed_field
class Patient(BaseModel):
    name:str
    age:int
    height:float # kg
    weight:float # cm
    contacts:Dict[str,str]

    @model_validator(mode="after")
    def validate_patient(cls, model):
        if model.age > 60 and "emergency" not in model.contacts:
            raise ValueError("Patients over 60 must have an emergency contact.")
        return model
    @computed_field
    @property
    def bmi(self) -> float:
        return round(self.weight / ((self.height / 100) ** 2), 2)  # BMI = weight(kg) / (height(m))^2

    @computed_field
    @property
    def health(self)->str:
        if self.bmi > 24:
            return "Unhealthy"
        elif self.bmi >18 and self.bmi<24:
            return "Healthy"
    

def print_details(patient: Patient) -> None:
    print(f"Name: {patient.name}")
    print(f"Age: {patient.age}")
    print(f"Contacts: {patient.contacts}")
    print(f"Height: {patient.height}")
    print(f"Weight: {patient.weight}")
    print(f"BMI: {patient.bmi}")
    print(f"Health Status: {patient.health}")

data = {
    "name": "John Doe",
    "age": 65,
    "height":166,
    "weight":56,
    "contacts": {
        "phone": "123-456-7890",
        "emergency":"098-765-4321"
    }
}

patient1 = Patient(**data)
print_details(patient1)