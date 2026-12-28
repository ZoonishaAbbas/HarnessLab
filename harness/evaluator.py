import json
from harness.history import HISTORY_FILE


def evaluate_runs():
    with open(HISTORY_FILE, "r", encoding="utf-8") as file:
        history = json.load(file)

    total = len(history)
    successful = sum(1 for item in history if item["verified"])
    failed = total - successful
    retries = sum(1 for item in history if item["attempt"] > 1)

    success_rate = (successful / total * 100) if total else 0

    return {
        "total_executions": total,
        "successful_executions": successful,
        "failed_verifications": failed,
        "retries": retries,
        "success_rate": round(success_rate, 2)
    }