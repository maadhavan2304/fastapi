from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, EmailStr, Field
from typing import List

# IMPORTANT: this must exist
app = FastAPI()

# ----------------------
# In-memory storage
# ----------------------
doctors = []
patients = []

# ----------------------
# Models
# ----------------------

class Doctor(BaseModel):
    id: int
    name: str
    specialization: str
    email: EmailStr
    is_active: bool = True


class Patient(BaseModel):
    id: int
    name: str
    age: int = Field(gt=0)
    phone: str


# ----------------------
# Doctor APIs
# ----------------------

@app.post("/doctors")
def create_doctor(doctor: Doctor):
    # check duplicate ID
    for d in doctors:
        if d.id == doctor.id:
            raise HTTPException(status_code=400, detail="Doctor ID already exists")

    doctors.append(doctor)
    return {"message": "Doctor created", "data": doctor}


@app.get("/doctors", response_model=List[Doctor])
def get_doctors():
    return doctors


@app.get("/doctors/{doctor_id}")
def get_doctor(doctor_id: int):
    for doctor in doctors:
        if doctor.id == doctor_id:
            return doctor
    raise HTTPException(status_code=404, detail="Doctor not found")


# ----------------------
# Patient APIs
# ----------------------

@app.post("/patients")
def create_patient(patient: Patient):
    # check duplicate ID
    for p in patients:
        if p.id == patient.id:
            raise HTTPException(status_code=400, detail="Patient ID already exists")

    patients.append(patient)
    return {"message": "Patient created", "data": patient}


@app.get("/patients", response_model=List[Patient])
def get_patients():
    return patients