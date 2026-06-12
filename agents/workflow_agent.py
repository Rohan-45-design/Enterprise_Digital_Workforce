from tools.gemini_client import generate_response


def workflow_agent(issue, knowledge):

    print("[Workflow Agent] Generating workflow outputs...")

    prompt = f"""
    Enterprise Issue:
    {issue}

    Knowledge Retrieved:
    {knowledge}

    Generate:
    1. Incident summary
    2. Recommended actions
    3. Escalation response
    """

    response = generate_response(prompt)

    return response