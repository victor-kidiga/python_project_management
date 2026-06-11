import json
import os

FILE = "data/database.json"


def load_data():
    try:
        if not os.path.exists(FILE):
            return {"users": []}

        with open(FILE, "r") as f:
            return json.load(f)

    except (json.JSONDecodeError, FileNotFoundError):
        return {"users": []}


def save_data(data):
    with open(FILE, "w") as f:
        json.dump(data, f, indent=4)