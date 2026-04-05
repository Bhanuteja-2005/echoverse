import os
import sys
import json
from contextlib import asynccontextmanager
from fastapi import FastAPI
from apscheduler.schedulers.background import BackgroundScheduler
from dotenv import load_dotenv

# Load .env
load_dotenv(dotenv_path=os.path.join(os.path.dirname(__file__), '..', '.env'))

from models import UserProfile
from generator import generate_story
from chapter_manager import get_next_chapter
from evaluator import evaluate_chapter

scheduler = BackgroundScheduler()

BASE_DIR = os.path.dirname(__file__)
USER_PROFILES_PATH = os.path.join(BASE_DIR, "data", "user_profiles.json")


def load_all_profiles() -> list:
    if not os.path.exists(USER_PROFILES_PATH):
        return []
    with open(USER_PROFILES_PATH) as f:
        return json.load(f)


def save_profile(profile: UserProfile):
    profiles = load_all_profiles()
    names = [p["name"] for p in profiles]
    data = profile.model_dump()
    if profile.name not in names:
        profiles.append(data)
    else:
        profiles = [data if p["name"] == profile.name else p for p in profiles]
    os.makedirs(os.path.dirname(USER_PROFILES_PATH), exist_ok=True)
    with open(USER_PROFILES_PATH, "w") as f:
        json.dump(profiles, f, indent=2)


def weekly_chapter_job():
    """APScheduler: auto-generate next chapter for every registered user weekly."""
    profiles = load_all_profiles()
    for p in profiles:
        try:
            profile = UserProfile(**p)
            chapter = get_next_chapter(profile.name)
            story, choices, meta = generate_story(profile, chapter)
            print(f"[Scheduler] ✓ Chapter {chapter} generated for {profile.name}")
        except Exception as e:
            print(f"[Scheduler] ✗ Failed for {p.get('name')}: {e}")


@asynccontextmanager
async def lifespan(app: FastAPI):
    scheduler.add_job(weekly_chapter_job, "interval", weeks=1, id="weekly_chapters")
    scheduler.start()
    print("✓ Weekly scheduler started")
    yield
    scheduler.shutdown()


app = FastAPI(title="EchoVerse API v2", lifespan=lifespan)


@app.post("/generate_chapter")
def generate_chapter(profile: UserProfile, choice: int | None = None):
    save_profile(profile)
    chapter = get_next_chapter(profile.name)
    story, choices, meta = generate_story(profile, chapter, choice)
    eval_score = evaluate_chapter(story, profile.mood, choices)
    return {
        "chapter": chapter,
        "story": story,
        "choices": choices,
        "meta": {**meta, "ragas_score": eval_score}
    }


@app.get("/health")
def health():
    return {"status": "ok", "scheduler_running": scheduler.running}


@app.get("/users")
def list_users():
    return load_all_profiles()
