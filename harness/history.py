import json
import os
from datetime import datetime

HISTORY_FILE = "logs/history.json"


def save_history(action, status, verified, attempt):
    os.makedirs("logs", exist_ok=True)

    history = []

    if os.path.exists(HISTORY_FILE):
        with open(HISTORY_FILE, "r", encoding="utf-8") as file:
            history = json.load(file)

    record = {
        "timestamp": datetime.now().isoformat(),
        "action": action,
        "status": status,
        "verified": verified,
        "attempt": attempt
    }

    history.append(record)

    with open(HISTORY_FILE, "w", encoding="utf-8") as file:
        json.dump(history, file, indent=4)