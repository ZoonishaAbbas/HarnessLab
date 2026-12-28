
ALLOWED_ACTIONS = [
    "read_file",
    "write_file",
    "run_tests"
]

SENSITIVE_ACTIONS = [
    "run_python",
    "delete_file",
    "install_package"
]


def check_permission(action):
    if action in ALLOWED_ACTIONS:
        return True

    if action in SENSITIVE_ACTIONS:
        approval = input(f"Allow {action}? (yes/no): ")
        return approval.strip().lower() == "yes"

    return False
