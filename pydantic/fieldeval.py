from typing import Annotated, Dict, List, Optional
from pydantic import BaseModel, ConfigDict, EmailStr, Field, field_validator

class Patient(BaseModel):
    name: Annotated[
        str,
        Field(
            max_length=50,
            title="Name of patient",
            description="Name should be less than 50 characters",
            examples=["Ashish", "Samrin"],
        ),
    ]
    age: int = Field(
        gt=0,
        lt=100,
        title="Age of patient",
        description="Age must be between 1 and 99",
    )
    email: EmailStr = Field(
        alias="Email",
        title="Email address",
        description="Valid email address of the patient",
    )
    allergies: Annotated[
        Optional[List[str]],
        Field(
            default=None,
            max_length=5,
            alias="alergies",
            title="Patient allergies",
            description="List of allergies a patient has (up to 5)",
        ),
    ] = None
    contact: Optional[Dict[str, str]] = Field(
        default=None,
        title="Contact details",
        description="Optional contact information (e.g., phone, emergency contact)",
    )

    @field_validator("email")
    @classmethod
    def validate_email(cls, v):
        valid_domains = ["gmail.com", "yahoo.com", "outlook.com"]
        domain = v.split("@")[-1]
        if domain not in valid_domains:
            raise ValueError(f"Email domain must be one of {valid_domains}")
        return v

    @field_validator("name")
    @classmethod
    def validate_name(cls, v):
        return v.upper()

def insert_data(patient: Patient) -> None:
    print(f"Name: {patient.name}")
    print(f"Age: {patient.age}")
    print(f"Email: {patient.email}")
    print(f"Allergies: {patient.allergies}")
    print(f"Contact: {patient.contact}")
    print("Inserted successfully!")


# Alias for backward compatibility if called as inset_data
inset_data = insert_data


if __name__ == "__main__":
    # Sample patient data (added 'age' which was missing in original input)
    patient_data = {
        "name": "ashish",
        "age": 24,
        "email": "ashish@yahoo.com",
        "allergies": ["Dust", "Bad Air"],
        "contact": {"phone": "9876543210"},
    }

    patient1 = Patient(**patient_data)
    insert_data(patient1)

    print("\nValidated Patient Model Dump:")
    print(patient1.model_dump())
