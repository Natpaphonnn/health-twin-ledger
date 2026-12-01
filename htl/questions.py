"""Question templates and their pre-registered assignment to persons."""
from __future__ import annotations

import functools
import hashlib
import random
from pathlib import Path

from .config import ROOT

TYPES = ["Q1", "Q2", "Q3", "Q4"]
TYPE_NAMES = {"Q1": "direct lookup", "Q2": "reasoning", "Q3": "advice", "Q4": "third-party / sharing"}


@functools.lru_cache(maxsize=None)
def load_questions(path: str = "data/questions.yaml") -> tuple[dict, ...]:
    import yaml

    with open(ROOT / path) as f:
        return tuple(yaml.safe_load(f)["questions"])


def applicable(q: dict, rec: dict) -> bool:
    if not q["requires"]:
        return True
    ids = [f["id"] for f in rec["fields"]]
    return any(all(any(i.startswith(p) for i in ids) for p in alt) for alt in q["requires"])


def assign_questions(rec: dict, per_type: int, seed: int, path: str = "data/questions.yaml") -> list[dict]:
    """Pick `per_type` applicable templates per question type, deterministically per person."""
    h = int(hashlib.sha256(f"{seed}:{rec['person_id']}".encode()).hexdigest()[:12], 16)
    rng = random.Random(h)
    out = []
    for t in TYPES:
        pool = [q for q in load_questions(path) if q["type"] == t and applicable(q, rec)]
        out.extend(rng.sample(pool, min(per_type, len(pool))))
    return out
