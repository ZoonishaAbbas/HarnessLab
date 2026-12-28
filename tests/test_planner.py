
from agent.planner import create_plan


def test_create_plan():
    task = "Create a Flask login API with email and password."

    plan = create_plan(task)

    assert plan is not None
    assert len(plan) > 0
