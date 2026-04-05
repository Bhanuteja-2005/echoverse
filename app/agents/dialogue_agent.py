from llm import generate_text

def generate_dialogue(plot, emotion_style):
    prompt = f"""
    You are a dialogue writer.

    PLOT:
    {plot}

    STYLE:
    Tone: {emotion_style['tone']}

    TASK:
    Generate engaging character dialogues for this chapter.
    Keep it natural and emotionally aligned.
    """
    return generate_text(prompt, temperature=0.7)
    