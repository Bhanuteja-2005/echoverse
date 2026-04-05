from llm import generate_text

def generate_choices(story, emotion_style):
    prompt = f"""
    You are designing interactive story choices.

    STORY:
    {story}

    STYLE:
    Tone: {emotion_style['tone']}

    TASK:
    Generate 3 meaningful choices for the user.

    Requirements:
    - Each choice leads to a different direction
    - Keep them short and impactful
    """

    output = generate_text(prompt, temperature=0.9)

    return [c.strip() for c in output.split("\n") if c.strip()]