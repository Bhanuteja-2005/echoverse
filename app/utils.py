import json
import os

DATA_PATH = "data/stories.json"

def save_story(profile, story):
    data = []

    if os.path.exists(DATA_PATH):
        with open(DATA_PATH, "r") as f:
            data = json.load(f)

    entry = {
        "name": profile.name,
        "story": story
    }

    data.append(entry)

    with open(DATA_PATH, "w") as f:
        json.dump(data, f, indent=4)