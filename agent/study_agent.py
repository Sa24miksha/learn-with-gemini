from utils.gemini_runner import run_gemini

def study_agent(topic: str) -> str:
    """
    Combines system prompt + user input
    and sends it to Gemini.
    """
    with open("prompts/system_prompt.txt", "r") as f:
        system_prompt = f.read()

    final_prompt = f"""
{system_prompt}

Topic: {topic}
"""

    response = run_gemini(final_prompt)
    return response
