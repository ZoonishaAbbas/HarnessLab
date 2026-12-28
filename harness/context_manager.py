from harness.project_inspector import inspect_project
from harness.instruction_reader import read_instructions

def build_context():
    structure = inspect_project()
    instructions = read_instructions()

    return {
        "project_structure": structure,
        "instructions": instructions
    }