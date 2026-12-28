
from harness.instruction_reader import read_instructions


def test_read_instructions():
    instructions = read_instructions()

    assert instructions is not None
    assert len(instructions) > 0
