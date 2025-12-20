import requests
from audit_logger import log_action

BASE_URL = "http://localhost:8000"

def run_agent():
    patient = requests.get(
        f"{BASE_URL}/search_patient",
        params={"full_name": "Ravi Kumar"}
    ).json()
    log_action("search_patient", patient)

    insurance = requests.get(
        f"{BASE_URL}/check_insurance",
        params={"patient_id": patient["patient_id"], "service": "cardiology"}
    ).json()
    log_action("check_insurance", insurance)

    slots = requests.get(
        f"{BASE_URL}/find_slots",
        params={"specialty": "cardiology", "date_range": "next_week"}
    ).json()
    log_action("find_slots", slots)

    appointment = requests.post(
        f"{BASE_URL}/book_appointment",
        params={
            "patient_id": patient["patient_id"],
            "slot_id": slots["slots"][0]["slot_id"],
            "dry_run": True
        }
    ).json()
    log_action("book_appointment", appointment)

    print("Final Output:", appointment)

if _name_ == "_main_":
    run_agent()