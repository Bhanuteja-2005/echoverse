from llm import generate_text

def generate_plot(profile, context, emotion_style, chapter):
    prompt = f"""
    You are a story plot planner.

    USER:
    {profile.name}
    Traits: {', '.join(profile.traits)}
    Interests: {', '.join(profile.interests)}

    STORY SO FAR:
    {context}

    STYLE:
    Tone: {emotion_style['tone']}
    Theme: {emotion_style['theme']}

    TASK:
    Create a structured outline for Chapter {chapter}.

    Include:
    - Main event
    - Conflict
    - Twist
    - Ending hook
    """

    return generate_text(prompt, temperature=0.7)