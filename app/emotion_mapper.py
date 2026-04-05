"""
emotion_mapper.py

Maps HuggingFace sentiment labels to rich narrative style objects.
Designed to be swapped with a fine-tuned PyTorch model returning
granular labels (melancholic, euphoric, anxious, hopeful, etc.)
without changing the downstream interface.
"""

STYLE_MAP = {
    "POSITIVE": {
        "tone": "uplifting and adventurous",
        "pacing": "fast",
        "theme": "growth and opportunity",
        "color": "golden",
    },
    "NEGATIVE": {
        "tone": "dark and introspective",
        "pacing": "slow",
        "theme": "conflict and struggle",
        "color": "grey",
    },
    # Fine-grained labels (ready for PyTorch custom model)
    "MELANCHOLIC": {
        "tone": "wistful and reflective",
        "pacing": "slow",
        "theme": "loss and longing",
        "color": "blue",
    },
    "EUPHORIC": {
        "tone": "electric and breathless",
        "pacing": "very fast",
        "theme": "triumph and wonder",
        "color": "gold",
    },
    "ANXIOUS": {
        "tone": "tense and fragmented",
        "pacing": "erratic",
        "theme": "uncertainty and hidden danger",
        "color": "red",
    },
    "HOPEFUL": {
        "tone": "warm and quietly determined",
        "pacing": "moderate",
        "theme": "perseverance and new beginnings",
        "color": "amber",
    },
}

DEFAULT_STYLE = {
    "tone": "neutral and observational",
    "pacing": "moderate",
    "theme": "exploration",
    "color": "white",
}


def map_emotion_to_style(sentiment: dict) -> dict:
    label = sentiment.get("label", "").upper()
    return STYLE_MAP.get(label, DEFAULT_STYLE)
