
import subprocess
import sys
from pathlib import Path

from harness.permission_manager import check_permission


PROJECT_DIR = Path(__file__).resolve().parent.parent
GENERATED_DIR = (PROJECT_DIR / "workspace" / "generated").resolve()


def read_file(path):
    return Path(path).read_text(encoding="utf-8")


def write_file(path, content):
    target = Path(path).resolve()

    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(content, encoding="utf-8")

    return f"File saved: {target}"


def run_python(path, test_input=""):
    target = Path(path).resolve()

    # Restrict execution to generated Python files
    if target.suffix != ".py" or not target.is_relative_to(GENERATED_DIR):
        raise ValueError(
            "Only Python files inside workspace/generated can be executed."
        )

    if not target.is_file():
        raise FileNotFoundError(f"File not found: {target}")

    result = subprocess.run(
        [sys.executable, str(target)],
        cwd=str(GENERATED_DIR),
        input=test_input,
        capture_output=True,
        text=True,
        timeout=15
    )

    output = result.stdout + result.stderr

    if result.returncode != 0:
        raise RuntimeError(
            output or f"Program exited with code {result.returncode}"
        )

    return output or "Program executed successfully."


def run_tests():
    result = subprocess.run(
        [sys.executable, "-m", "pytest"],
        cwd=str(PROJECT_DIR),
        capture_output=True,
        text=True,
        timeout=60
    )

    output = result.stdout + result.stderr

    if result.returncode != 0:
        raise RuntimeError(output or "Tests failed.")

    return output


AVAILABLE_TOOLS = {
    "read_file": read_file,
    "write_file": write_file,
    "run_python": run_python,
    "run_tests": run_tests
}


def execute_tool(action, *args):
    if action not in AVAILABLE_TOOLS:
        return {
            "status": "error",
            "result": "Unknown tool."
        }

    if not check_permission(action):
        return {
            "status": "denied",
            "result": "Permission denied."
        }

    try:
        result = AVAILABLE_TOOLS[action](*args)

        return {
            "status": "success",
            "result": result
        }

    except Exception as error:
        return {
            "status": "error",
            "result": str(error)
        }
