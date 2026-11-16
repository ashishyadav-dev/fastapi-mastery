from fastapi import FastAPI, HTTPException, Path,Query
from fastapi.responses import JSONResponse
import json
from pydantic import BaseModel,Field,computed_field
from typing import Annotated,Literal,Optional

app = FastAPI()
class Patient(BaseModel):
    id: Annotated[str, Field(..., description="The ID of the patient",examples=['P001','P002'])]
    name: Annotated[str, Field(..., description="The name of the patient",examples=['Ashish','Samrin khan'])]
    age: Annotated[int, Field(..., gt=0,lt=110,description="Age of the patient",examples=[19])]
    city: Annotated[str,Field(...,description="City of the patiend where he living",examples=['Amanpur'])]
    gender: Annotated[Literal["Male","Female","others"],Field(...,description="Gender of the patient",examples=['Male'])]
    height: Annotated[float,Field(...,description="Height of the patient",examples=[1.67])]
    weight: Annotated[float,Field(...,description="Weight of the patient",examples=[56])]

    @computed_field
    @property
    def bmi(self)->float:
        return round(self.weight/(self.height**2),)

    @computed_field
    @property
    def verdict(self)->str:
        if self.bmi < 18.5 and self.bmi >16:
            return "UnderWeight"
        elif self.bmi <25:
            return "Normal"
        else:
            return "Chuda hua"

class PatientUpdate(BaseModel):
    name: Annotated[Optional[str], Field(default=None)]
    age: Annotated[Optional[int], Field(default=None, gt=0, lt=110)]
    city: Annotated[Optional[str], Field(default=None)]
    gender: Annotated[Optional[Literal["Male", "Female", "others"]], Field(default=None)]
    height: Annotated[Optional[float], Field(default=None)]
    weight: Annotated[Optional[float], Field(default=None)]

@app.get("/")
async def read_root():
    return {"message": "Hello, World!"}

def load_data():
    with open("patients.json",'r') as f:
        data = json.load(f)
    return data

def save_data(data):
    with open('patients.json','w') as f:
        json.dump(data,f)

@app.get("/view_data")
def patients_records():
    data = load_data()
    return data

@app.get("/patients/{patient_id}")
def get_patient_by_id(patient_id: str = Path(..., description="The ID of the patient to retrieve",)):
    data = load_data()
    for patient in data:
        if patient["id"] == patient_id:
            return patient
    raise HTTPException(status_code=404, detail=f"Patient with ID '{patient_id}' not found")

@app.get("/sort_patients")
def sort_patients(sort_by: str = Query(..., description="The field to sort patients by (e.g., 'name', 'age')"),order: str = Query(..., description="The order of sorting ('asc' for ascending, 'desc' for descending)")):
    data = load_data()
    if sort_by not in data[0]:
        raise HTTPException(status_code=400, detail=f"Invalid sort field '{sort_by}'")
    reverse_order = True if order == "desc" else False
    sorted_data = sorted(data, key=lambda x: x[sort_by], reverse=reverse_order)
    return sorted_data

@app.post('/create')
def create_patient(patient: Patient):
    data = load_data()
    if any(p.get("id") == patient.id for p in data):
        raise HTTPException(status_code=400, detail=f"Patient id: {patient.id} already exists in the database")

    data.append(patient.model_dump())
    save_data(data)
    return JSONResponse(status_code=201, content={"message": "Successfully saved the new data"})

@app.put('/update/{patient_id}')    
def update_patient(patient_id: str, patient_update: PatientUpdate):         
    data = load_data()
    for index, patient in enumerate(data):
        if patient["id"] == patient_id:
            update_data = patient_update.model_dump(exclude_unset=True)
            patient.update(update_data)
            
            try:
                patient_pydantic = Patient(**patient)
                data[index] = patient_pydantic.model_dump()
            except Exception:
                data[index] = patient
                
            save_data(data)
            return {"message": f"Patient with ID '{patient_id}' updated successfully", "data": data[index]}
            
    raise HTTPException(status_code=404, detail=f"Patient with ID '{patient_id}' not found")

@app.delete('/delete/{patient_id}')                         
def delete_patient(patient_id: str):                
    data = load_data()
    for index, patient in enumerate(data):
        if patient["id"] == patient_id:
            deleted_patient = data.pop(index)
            save_data(data)
            return {"message": f"Patient with ID '{patient_id}' deleted successfully", "data": deleted_patient}
    raise HTTPException(status_code=404, detail=f"Patient with ID '{patient_id}' not found")
