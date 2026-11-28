import json
import os
from .assignment import Assignment

DATA_FILE = os.path.join(
    os.path.dirname(os.path.dirname(__file__)),
    "data",
    "assignments.json"
)


def load_assignments():
    if not os.path.exists(DATA_FILE):
        return []

    with open(DATA_FILE, "r") as file:
        data = json.load(file)

    return [Assignment.from_dict(item) for item in data]


def save_assignments(assignments):
    os.makedirs(os.path.dirname(DATA_FILE), exist_ok=True)

    with open(DATA_FILE, "w") as file:
        json.dump(
            [assignment.to_dict() for assignment in assignments],
            file,
            indent=4
        )