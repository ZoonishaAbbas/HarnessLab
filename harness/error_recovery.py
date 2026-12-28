
MAX_RETRIES = 2


def recover_error(result, attempt=0):
    if result.get("status") == "error":
        print("\n[RECOVERY] Execution error detected.")
        print("[RECOVERY] Error:", result.get("result"))

    elif result.get("verified") is False:
        print("\n[RECOVERY] Verification failed.")

    else:
        return "success"

    if attempt < MAX_RETRIES:
        print(f"[RECOVERY] Retry {attempt + 1}/{MAX_RETRIES} allowed.")
        return "retry"

    print("[RECOVERY] Maximum retries reached.")
    return "failed"
