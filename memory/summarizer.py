from agent.llm import generate


def summarize_conversation(messages):

    prompt = f"""
    Summarize this conversation briefly:

    {messages}
    """

    summary = generate(prompt)

    return summary