
from harness.permission_manager import check_permission


def test_read_file_allowed():
    assert check_permission("read_file") is True


def test_write_file_allowed():
    assert check_permission("write_file") is True


def test_run_tests_allowed():
    assert check_permission("run_tests") is True


def test_unknown_action_denied():
    assert check_permission("unknown_action") is False
