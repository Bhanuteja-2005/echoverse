from llm import generate_text
def compose_chapter(profile, plot, dialogue, context, emotion_style, chapter):
    prompt = f"""
    You are a master storyteller.

    USER:
    {profile.name}

    CONTEXT:
    {context}

    PLOT:
    {plot}

    DIALOGUE:
    {dialogue}

    STYLE:
    Tone: {emotion_style['tone']}
    Pacing: {emotion_style['pacing']}

    TASK:
    Write Chapter {chapter} as a complete narrative.

    Requirements:
    - Smooth storytelling
    - Integrate dialogue naturally
    - Maintain continuity
    - Keep emotional depth
    """

    return generate_text(prompt, temperature=0.9)