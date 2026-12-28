
from harness.execution_engine import execute_action


def test_read_file_execution():
    result = execute_action("read_file", "workspace/AGENTS.md")

    assert isinstance(result, dict)
    assert result.get("status") == "success"
    assert result.get("verified") is True
