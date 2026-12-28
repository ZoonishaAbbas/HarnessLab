
import re
from pathlib import Path

from agent.planner import create_plan
from agent.llm import generate_response
from harness.execution_engine import execute_action


PROJECT_DIR = Path(__file__).resolve().parent.parent
OUTPUT_DIR = PROJECT_DIR / "workspace" / "generated"


def run_agent(task):
    print("\n[AGENT] Understanding task...")

    plan = create_plan(task)

    print("\n[AGENT] Execution plan generated.")
    print(plan)

    task_lower = task.lower()

    # Run existing project tests
    if "test" in task_lower:
        return execute_action("run_tests")

    coding_words = [
        "create", "write", "generate",
        "build", "implement", "develop"
    ]

    if not any(word in task_lower for word in coding_words):
        return {
            "status": "error",
            "result": "Please provide a coding or testing task."
        }

    print("\n[AGENT] Generating code...")

    prompt = f"""
You are an expert software developer.

User task:
{task}

Instructions:
- Build exactly what the user requested.
- Use appropriate Python libraries and frameworks.
- Return complete, executable source code.
- Include necessary imports and error handling.
- For dashboards, create a functional web dashboard.
- Do not generate a calculator unless requested.
- Return code only.
- Do not use Markdown code fences.
"""

    code = generate_response(prompt)

    if not code:
        return {
            "status": "error",
            "result": "Code generation failed."
        }

    code = code.strip()

    if code.startswith("```"):
        code = code.split("\n", 1)[1]
        if code.endswith("```"):
            code = code[:-3].strip()

    # Create a task-specific filename
    filename = re.sub(
        r"[^a-zA-Z0-9]+",
        "_",
        task.lower()
    ).strip("_")[:40]

    if not filename:
        filename = "generated_project"

    output_path = OUTPUT_DIR / f"{filename}.py"

    print("\n[AGENT] Saving generated code...")

    save_result = execute_action(
        "write_file",
        str(output_path),
        code
    )

    if save_result.get("status") != "success":
        return {
            "status": "error",
            "result": "Could not save generated code.",
            "details": save_result
        }

    print(f"\n[AGENT] Code saved: {output_path}")

    return {
        "status": "success",
        "message": "Code generated and saved successfully.",
        "file": str(output_path),
        "code": code,
        "verified": save_result.get("verified", False)
    }
