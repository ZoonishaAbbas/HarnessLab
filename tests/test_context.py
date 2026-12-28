
from harness.context_manager import build_context


def test_build_context():
    context = build_context()

    assert context is not None
    assert len(context) > 0
