
from agent.llm import generate_response


def test_llm_generates_response():
    response = generate_response(
        "Reply with exactly: HarnessLab connected."
    )

    assert response is not None
    assert "HarnessLab connected" in response
