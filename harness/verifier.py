
def verify_result(result):
    if not isinstance(result, dict):
        return False

    if result.get("status") != "success":
        return False

    output = result.get("result", "")

    if isinstance(output, str) and "no tests ran" in output.lower():
        return False

    if isinstance(output, str) and "failed" in output.lower():
        return False

    return True
