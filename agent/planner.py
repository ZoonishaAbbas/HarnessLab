from agent.llm import generate_response

def create_plan(task):
    prompt = f"""
    Create a short coding plan for this task:
    {task}

    Return plain text only.
    Do not call tools.
    Maximum 100 words.
    """

    return generate_response(prompt)