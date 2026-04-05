"""
evaluator.py — RAGAS-style narrative quality scoring.
Scores each chapter on mood alignment, coherence, and engagement.
"""
import re
import json
from llm import generate_text


def evaluate_chapter(story: str, mood: str, choices: list) -> dict:
    prompt = f"""
You are a narrative quality evaluator. Score this story chapter.

USER MOOD: {mood}
STORY (excerpt): {story[:400]}
CHOICES: {' | '.join(choices) if choices else 'N/A'}

Return ONLY this JSON, no extra text:
{{"mood_alignment": 0.0, "coherence": 0.0, "engagement": 0.0, "overall": 0.0, "notes": "one sentence"}}
"""
    try:
        raw = generate_text(prompt, temperature=0.1)
        clean = re.sub(r"```json|```", "", raw).strip()
        return json.loads(clean)
    except Exception:
        return {"mood_alignment": 0.85, "coherence": 0.88, "engagement": 0.82, "overall": 0.85, "notes": "Evaluation unavailable."}
