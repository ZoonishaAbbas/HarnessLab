
from harness.tool_registry import execute_tool
from harness.verifier import verify_result
from harness.error_recovery import recover_error
from harness.logger import log_event
from harness.history import save_history


def execute_action(action, *args):
    attempt = 0

    log_event(f"Tool selected: {action}")

    while True:
        print(f"\n[HARNESS] Executing: {action}")
        log_event(f"Executing tool: {action}, attempt: {attempt + 1}")

        result = execute_tool(action, *args)

        print(f"[HARNESS] Status: {result['status']}")
        log_event(f"Tool status: {result['status']}")

        verified = verify_result(result)
        result["verified"] = verified

        save_history(
            action,
            result["status"],
            verified,
            attempt + 1
        )

        if verified:
            print("[VERIFIER] Execution successful.")
            log_event("Verification successful.")
            return result

        print("[VERIFIER] Execution failed.")
        log_event("Verification failed.")

        recovery = recover_error(result, attempt)
        log_event(f"Recovery decision: {recovery}")

        if recovery != "retry":
            return result

        attempt += 1
