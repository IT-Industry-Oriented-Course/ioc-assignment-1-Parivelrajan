import json
from datetime import datetime

def log_action(action, data):
    log_entry = {
        "timestamp": datetime.utcnow().isoformat(),
        "action": action,
        "data": data
    }
    with open("audit.log", "a") as f:
        f.write(json.dumps(log_entry) + "\n")