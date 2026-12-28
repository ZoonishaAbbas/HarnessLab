
from harness.project_inspector import inspect_project


def test_inspect_project():
    result = inspect_project()

    assert isinstance(result, list)
    assert len(result) > 0
