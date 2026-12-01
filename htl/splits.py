"""Pre-registered person splits (by position in the seed-shuffled record list)."""
from __future__ import annotations


def split_persons(person_ids: list[str], cfg: dict, source: str = "synthea") -> dict[str, list[str]]:
    ids = list(person_ids)
    out = {}
    for name, (lo, hi) in cfg["splits"][source].items():
        out[name] = ids[lo - 1: hi]
    return out
