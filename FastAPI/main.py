from fastapi import FastAPI,Path,HTTPException,Query
from pydantic import BaseModel,Field,computed_field
from fastapi.responses import JSONResponse
from typing import Annotated,Literal,Optional
import json

app=FastAPI()

class Patient(BaseModel):
    id:Annotated[str,Field(...,description="ID of the patient",example="P001")]
    name: Annotated[str,Field(...,description="Name of the patient",example="John Doe")]
    city: Annotated[str,Field(...,description="City of the patient",example="Bangalore")]
    age: Annotated[int,Field(...,gt=0,lt=150,description="Age of the patient",example=25)]
    gender: Annotated[Literal['male','female','other'],Field(...,description="Gender of the patient",example="male")]
    height: Annotated[float,Field(...,gt=0,description="Height of the patient in meters",example=1.75)]
    weight: Annotated[float,Field(...,gt=0,description="Weight of the patient in kg",example=70.0)]

class PatientUpdate(BaseModel):
    name: Annotated[Optional[str], Field(default=None)]
    city: Annotated[Optional[str], Field(default=None)]
    age: Annotated[Optional[int], Field(default=None, gt=0)]
    gender: Annotated[Optional[Literal['male', 'female']], Field(default=None)]
    height: Annotated[Optional[float], Field(default=None, gt=0)]
    weight: Annotated[Optional[float], Field(default=None, gt=0)]

    @computed_field
    @property
    def bmi(self)->float:
        bmi=round(self.weight/(self.height**2),2)
        return bmi
    
    @computed_field
    @property
    def verdict(self) -> str:

        if self.bmi < 18.5:
            return 'Underweight'
        elif self.bmi < 25:
            return 'Normal'
        elif self.bmi < 30:
            return 'Normal'
        else:
            return 'Obese'
    

def load_data():
    with open("patients.json","r") as f:
        data=json.load(f)
    return data    
def save_data(data):
    with open("patients.json","w") as f:
        json.dump(data,f,indent=4)
@app.get("/")
def hello():
    return {"message":"Patient Management System API"}

@app.get("/about")
def about():
    return {"message":"A fully fuction API for managing patients, doctors, appointments and medical records."}    

@app.get("/view")
def view():
    data=load_data()
    return data

@app.get("/patients/{patient_id}")
def get_patients(patient_id: str = Path(..., description="The ID of the patient to retrieve",example="P001")):
    data=load_data()
    if patient_id in data:
        return data[patient_id]
    raise HTTPException(status_code=404,detail="Patient not found")   

@app.get('/sort')
def sort_patients(sort_by:str=Query(...,description="Sort on the basis of height / weight / bmi"),
                                    order:str=Query("asc",description="Sort in ascending or descending order",example="asc")):
    valid_fields=["height","weight","bmi"]
    if sort_by not in valid_fields:
        raise HTTPException(status_code=400,detail=f"Invalid sort field. Valid fields are: {', '.join(valid_fields)}")
    
    if order not in ["asc","desc"]:
        raise HTTPException(status_code=400,detail="Invalid sort order. Valid orders are: asc, desc")
    data=load_data()
    sorted_data=sorted(data.values(),key=lambda x:x[sort_by],reverse=(order=="desc"))
    return sorted_data

@app.post('/create')
def create_patient(patient:Patient):
    data=load_data()
    if patient.id in data:
        raise HTTPException(status_code=400,detail="Patient with this ID already exists")
    data[patient.id]=patient.model_dump(exclude=['id'])

    save_data(data)
    return JSONResponse(content={"message":"Patient created successfully"},status_code=201)

@app.put('/edit/{patient_id}')
def update_patient(patient_id:str,patient_update:PatientUpdate):
    data=load_data()
    if patient_id not in data:
        raise HTTPException(status_code=404,detail="Patient not found")
    existing_patient=data[patient_id]

    updated_patient_info=patient_update.model_dump(exclude_unset=True)

    for key,value in updated_patient_info.items():
        existing_patient[key]=value

    existing_patient['id']=patient_id
    patient_pydantic_obj=Patient(**existing_patient)
    patient_pydantic_obj.model_dump(exclude='id')    
    data[patient_id]=existing_patient    
    save_data(data)
    return JSONResponse(content={"message":"Patient updated successfully"},status_code=200)

@app.delete('/delete/{patient_id}')
def delete_patient(patient_id:str):
    data=load_data()
    if patient_id not in data:
        raise HTTPException(status_code=404,detail="Patient not found")
    del data[patient_id]
    save_data(data)
    return JSONResponse(content={"message":"Patient deleted successfully"},status_code=200)    