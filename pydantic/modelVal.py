from typing import Annotated, Dict, List, Optional
from pydantic import BaseModel,field_validator, model_validator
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
    

def print_details(patient: Patient) -> None:
    print(f"Name: {patient.name}")
    print(f"Age: {patient.age}")
    print(f"Height: {patient.height}")
    print(f"Weight: {patient.weight}")
    print(f"Contacts: {patient.contacts}")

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