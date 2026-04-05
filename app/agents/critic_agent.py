from llm import generate_text
def critique(plot, dialogue, context):
    prompt = f"""
    You are a story critic.

    STORY CONTEXT:
    {context}

    PLOT:
    {plot}

    DIALOGUE:
    {dialogue}

    TASK:
    Evaluate:
    - Coherence
    - Emotional alignment
    - Engagement

    If issues exist, suggest improvements.
    If good, say "APPROVED".
    """

    

    return generate_text(prompt, temperature=0.3)