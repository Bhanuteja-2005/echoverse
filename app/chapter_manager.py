import json
import os

BASE_DIR = os.path.dirname(__file__)
FILE_PATH = os.path.join(BASE_DIR, "data", "chapters.json")


def load_data():
    os.makedirs(os.path.dirname(FILE_PATH), exist_ok=True)
    if not os.path.exists(FILE_PATH):
        return {}
    with open(FILE_PATH, "r") as f:
        return json.load(f)


def save_data(data):
    with open(FILE_PATH, "w") as f:
        json.dump(data, f, indent=4)


def get_next_chapter(user_name):
    data = load_data()
    if user_name not in data:
        data[user_name] = 1
    else:
        data[user_name] += 1
    save_data(data)
    return data[user_name]
