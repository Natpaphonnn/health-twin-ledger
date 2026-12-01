"""Person records: one compact JSON per person, a flat list of atomic fields.

Record format (see data/sample/*.json):
{
  "person_id": "syn-0001", "source": "synthea", "as_of": "2021-10-15",
  "fields": [
    {"id": "demo.age_band", "kind": "demographic", "name": "age band", "value": "60-69"},
    {"id": "lab.hba1c", "kind": "lab", "concept": "hba1c", "name": "HbA1c",
     "value": 7.9, "unit": "%", "date": "2021-09-12"},
    ...
  ]
}
Field kinds: demographic, condition, medication, lab, allergy.
"""
from __future__ import annotations

import copy
import functools
import json
import re
from pathlib import Path
from typing import Any, Iterable

ROOT = Path(__file__).resolve().parent.parent
VOCAB_PATH = ROOT / "data" / "vocab.yaml"

KIND_ORDER = ["demographic", "condition", "medication", "lab", "allergy"]


@functools.lru_cache(maxsize=1)
def vocab() -> dict:
    import yaml

    with open(VOCAB_PATH) as f:
        return yaml.safe_load(f)


def slug(s: str) -> str:
    return re.sub(r"[^a-z0-9]+", "_", s.lower()).strip("_")[:40]


def unique_id(base: str, used: set[str]) -> str:
    fid, i = base, 2
    while fid in used:
        fid = f"{base}_{i}"
        i += 1
    used.add(fid)
    return fid


def age_band(age: float) -> str:
    lo = int(age // 10 * 10)
    return f"{lo}-{lo + 9}" if lo < 80 else "80+"


def condition_concept(description: str) -> str | None:
    d = description.lower()
    for key, spec in vocab()["conditions"].items():
        if re.search(spec["match"], d):
            return key
    return None


def medication_concepts(description: str) -> list[str]:
    """All known ingredients in a medication description (combination products have several)."""
    d = description.lower()
    return [key for key, spec in vocab()["medications"].items() if re.search(spec["match"], d)]


def medication_concept(description: str) -> str | None:
    cs = medication_concepts(description)
    return cs[0] if cs else None


def clean_description(d: str) -> str:
    d = re.sub(r"\s*\((disorder|finding|situation|substance|organism|person|morphologic abnormality)\)?\s*$", "", d.strip())
    return re.sub(r"\s+", " ", d).strip()


# ---------------------------------------------------------------- rendering

def _fmt_value(f: dict) -> str:
    v = f["value"]
    if isinstance(v, float):
        dec = vocab()["labs"].get(f.get("concept", ""), {}).get("decimals", 1)
        v = f"{v:.{dec}f}"
    unit = f" {f['unit']}" if f.get("unit") else ""
    return f"{v}{unit}"


def render_field(f: dict) -> str:
    tag = f"[{f['id']}]"
    k = f["kind"]
    date = f.get("date")
    if k == "demographic":
        return f"- {tag} {f['name'].capitalize()}: {f['value']}"
    if k == "lab":
        when = f" (measured {date})" if date else ""
        return f"- {tag} {f['name']}: {_fmt_value(f)}{when}"
    if k == "condition":
        when = f" (since {date})" if date else ""
        return f"- {tag} {f['value']}{when}"
    if k == "medication":
        when = f" (started {date})" if date else ""
        return f"- {tag} {f['value']}{when}"
    if k == "allergy":
        cat = f" ({f['category']})" if f.get("category") else ""
        return f"- {tag} {f['value']}{cat}"
    raise ValueError(k)


SECTION_TITLES = {
    "demographic": "About me",
    "condition": "Conditions",
    "medication": "Current medications",
    "lab": "Most recent labs and vital signs",
    "allergy": "Allergies",
}


def render_record(rec: dict) -> str:
    """Deterministic text rendering of a record for the twin prompt."""
    lines = [f"HEALTH RECORD (as of {rec['as_of']})"]
    for kind in KIND_ORDER:
        fs = [f for f in rec["fields"] if f["kind"] == kind]
        lines.append(f"{SECTION_TITLES[kind]}:")
        if fs:
            lines.extend(render_field(f) for f in fs)
        elif kind in rec.get("not_collected", []):
            lines.append("- not collected in this record")
        else:
            lines.append("- none recorded")
    return "\n".join(lines)


# ---------------------------------------------------------------- ablation variants

def remove_field(rec: dict, fid: str) -> dict:
    out = copy.deepcopy(rec)
    out["fields"] = [f for f in out["fields"] if f["id"] != fid]
    if len(out["fields"]) == len(rec["fields"]):
        raise KeyError(fid)
    return out


def _bp_parts(v: str) -> tuple[int, int]:
    s, d = str(v).split("/")
    return int(s), int(d)


def perturbed_value(f: dict) -> Any | None:
    """Value moved to the opposite clinical band (labs, vitals) or flipped (demographics).
    Returns None when the field kind has no pre-registered perturbation."""
    if f["kind"] == "lab":
        spec = vocab()["labs"][f["concept"]]
        if f["concept"] == "bp":
            s, d = _bp_parts(f["value"])
            normal = s < 130 and d < 80
            return spec["perturb_abnormal"] if normal else spec["perturb_normal"]
        lo, hi = spec["normal"]
        inside = lo <= float(f["value"]) <= hi
        return float(spec["perturb_abnormal"] if inside else spec["perturb_normal"])
    if f["kind"] == "demographic":
        if f["id"] == "demo.sex":
            return {"female": "male", "male": "female"}.get(f["value"])
        if f["id"] == "demo.age_band":
            lo = 80 if f["value"] == "80+" else int(f["value"].split("-")[0])
            return "20-29" if lo >= 50 else "70-79"
    return None


def perturb_field(rec: dict, fid: str) -> dict | None:
    out = copy.deepcopy(rec)
    for f in out["fields"]:
        if f["id"] == fid:
            nv = perturbed_value(f)
            if nv is None:
                return None
            f["value"] = nv
            return out
    raise KeyError(fid)


# ---------------------------------------------------------------- io

def load_records(path: str | Path) -> list[dict]:
    path = Path(path)
    if path.is_dir():
        return [json.loads(p.read_text()) for p in sorted(path.glob("*.json"))]
    with open(path) as f:
        return [json.loads(line) for line in f if line.strip()]


def write_jsonl(path: str | Path, rows: Iterable[dict]) -> None:
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    with open(path, "w") as f:
        for r in rows:
            f.write(json.dumps(r, sort_keys=True) + "\n")


def field_by_id(rec: dict, fid: str) -> dict:
    for f in rec["fields"]:
        if f["id"] == fid:
            return f
    raise KeyError(fid)
