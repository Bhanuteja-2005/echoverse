from pydantic import BaseModel
from typing import List, Optional


class UserProfile(BaseModel):
    name: str
    traits: List[str]
    interests: List[str]
    mood: str


class EvalScore(BaseModel):
    mood_alignment: float
    engagement: float
    coherence: float
    overall: float
    notes: str


class ChapterMeta(BaseModel):
    sentiment: dict
    style: dict
    critic_iterations: int
    approved: bool
    ragas_score: Optional[EvalScore] = None


class ChapterResponse(BaseModel):
    chapter: int
    story: str
    choices: List[str]
    meta: ChapterMeta
