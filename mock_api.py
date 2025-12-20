from fastapi import FastAPI

app = FastAPI()

@app.get("/search_patient")
def search_patient(full_name: str):
    return {"patient_id": "PAT-10291", "full_name": full_name}

@app.get("/check_insurance")
def check_insurance(patient_id: str, service: str):
    return {"eligible": True, "payer": "ABC Health Insurance"}

@app.get("/find_slots")
def find_slots(specialty: str, date_range: str):
    return {
        "slots": [
            {"slot_id": "SLOT-33", "time": "2025-01-10T10:00"}
        ]
    }

@app.post("/book_appointment")
def book_appointment(patient_id: str, slot_id: str, dry_run: bool = True):
    return {
        "appointment_id": "APT-8891",
        "patient_id": patient_id,
        "slot_id": slot_id,
        "dry_run": dry_run
    }