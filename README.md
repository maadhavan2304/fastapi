# FastAPI Doctor & Patient Management API

## Overview

This project is a simple REST API built using FastAPI to manage Doctors and Patients. It demonstrates API design, data validation using Pydantic, and basic CRUD operations with in-memory storage.

---

## Tech Stack

* Python 3.9+
* FastAPI
* Pydantic
* Uvicorn

---

## Setup Instructions

### 1. Create Virtual Environment

```bash
python -m venv venv
```

### 2. Activate Environment

Windows (PowerShell):

```bash
venv\Scripts\Activate.ps1
```

Windows (CMD):

```bash
venv\Scripts\activate
```

---

### 3. Install Dependencies

```bash
pip install fastapi uvicorn "pydantic[email]"
```

---

### 4. Run the Server

```bash
uvicorn main:app --reload
```

---

### 5. Open API Docs

```
http://127.0.0.1:8000/docs
```

---

## API Endpoints

### Doctors

* POST /doctors – Create doctor
* GET /doctors – List doctors
* GET /doctors/{doctor_id} – Get doctor by ID

### Patients

* POST /patients – Create patient
* GET /patients – List patients

---

## Sample Request

### Create Doctor

```json
{
  "id": 1,
  "name": "Dr. Kumar",
  "specialization": "Cardiology",
  "email": "kumar@example.com",
  "is_active": true
}
```

### Create Patient

```json
{
  "id": 1,
  "name": "Arun",
  "age": 25,
  "phone": "9876543210"
}
```

---

## Validation

* Email must be valid
* Age must be greater than 0
* Duplicate IDs are not allowed

---

## Notes

* Data is stored in memory
* Uses HTTPException for error handling
