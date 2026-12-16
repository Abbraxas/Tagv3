"""Loads the one-line tag messages from data/messages.json."""
import json
import os
import random

with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "data", "messages.json"), encoding="utf-8") as f:
    DATA = json.load(f)
CATEGORIES = list(DATA)


class Picker:
    """Gives a different line each time, and only repeats after the whole list was used."""

    def __init__(self, category):
        self.pool = DATA.get(category) or DATA["general"]
        self.left = []

    def next(self) -> str:
        if not self.left:
            self.left = random.sample(self.pool, len(self.pool))
        return self.left.pop()
