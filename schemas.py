from pydantic import BaseModel

class PatientSearch(BaseModel):
    full_name: str

class InsuranceCheck(BaseModel):
    patient_id: str
    service: str

class SlotSearch(BaseModel):
    specialty: str
    date_range: str

class AppointmentBooking(BaseModel):
    patient_id: str
    slot_id: str