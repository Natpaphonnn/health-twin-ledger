"""Convert the official Synthea CSV sample to compact person records."""
from __future__ import annotations

import csv
import random
import re
from collections import defaultdict
from datetime import date
from pathlib import Path

from .records import (
    age_band,
    clean_description,
    condition_concept,
    medication_concept,
    medication_concepts,
    slug,
    unique_id,
    vocab,
)

LAB_MAP = {
    "Hemoglobin A1c/Hemoglobin.total in Blood": "hba1c",
    "Glucose": "glucose",
    "Glucose [Mass/volume] in Serum or Plasma": "glucose",
    "Creatinine": "creatinine",
    "Creatinine [Mass/volume] in Serum or Plasma": "creatinine",
    "Estimated Glomerular Filtration Rate": "egfr",
    "Glomerular filtration rate/1.73 sq M.predicted": "egfr",
    "Low Density Lipoprotein Cholesterol": "ldl",
    "High Density Lipoprotein Cholesterol": "hdl",
    "Total Cholesterol": "total_chol",
    "Triglycerides": "triglycerides",
    "Potassium": "potassium",
    "Potassium [Moles/volume] in Serum or Plasma": "potassium",
    "Sodium": "sodium",
    "Sodium [Moles/volume] in Serum or Plasma": "sodium",
    "Hemoglobin [Mass/volume] in Blood": "hemoglobin",
    "Alanine aminotransferase [Enzymatic activity/volume] in Serum or Plasma": "alt",
    "Microalbumin Creatinine Ratio": "uacr",
    "Body Mass Index": "bmi",
}
BP_SYS, BP_DIA = "Systolic Blood Pressure", "Diastolic Blood Pressure"

# Labs always preferred (in this order); fallbacks only fill up to MAX_LABS.
LAB_PREFERRED = ["bp", "bmi", "hba1c", "glucose", "creatinine", "egfr", "ldl", "hdl",
                 "total_chol", "triglycerides", "potassium", "hemoglobin"]
LAB_FALLBACK = ["sodium", "alt", "uacr"]
MAX_LABS, MAX_CONDITIONS, MAX_MEDS, MAX_ALLERGIES = 12, 6, 5, 3

CHRONIC = {"diabetes", "prediabetes", "hypertension", "hyperlipidemia", "diabetic_kidney",
           "coronary", "afib", "heart_failure", "metabolic_syndrome"}
COND_PRIORITY = ["diabetes", "prediabetes", "hypertension", "hyperlipidemia", "diabetic_kidney",
                 "diabetic_neuropathy", "diabetic_retinopathy", "coronary", "afib", "heart_failure",
                 "stroke", "metabolic_syndrome", "obesity", "anemia", "asthma", "copd", "osteoporosis",
                 "osteoarthritis"]


def _read(csv_dir: Path, name: str):
    with open(csv_dir / f"{name}.csv", newline="") as f:
        yield from csv.DictReader(f)


def _d(s: str) -> str:
    return s[:10]


def build_records(csv_dir: Path, n: int, seed: int) -> tuple[list[dict], dict]:
    csv_dir = Path(csv_dir)
    v = vocab()
    cond_ex = re.compile(v["condition_exclude_regex"], re.I)
    med_ex = re.compile(v["medication_exclude_regex"], re.I)

    patients = {r["Id"]: r for r in _read(csv_dir, "patients")}
    conds, meds, alls = defaultdict(list), defaultdict(list), defaultdict(list)
    for r in _read(csv_dir, "conditions"):
        if not r["STOP"]:
            conds[r["PATIENT"]].append(r)
    for r in _read(csv_dir, "medications"):
        if not r["STOP"]:
            meds[r["PATIENT"]].append(r)
    for r in _read(csv_dir, "allergies"):
        if not r["STOP"]:
            alls[r["PATIENT"]].append(r)

    labs: dict[str, dict[str, tuple[str, str]]] = defaultdict(dict)  # pid -> concept -> (date, value)
    bp: dict[str, dict[str, dict[str, str]]] = defaultdict(lambda: defaultdict(dict))
    last_obs: dict[str, str] = {}
    for r in _read(csv_dir, "observations"):
        pid, desc, dt = r["PATIENT"], r["DESCRIPTION"], r["DATE"]
        if dt > last_obs.get(pid, ""):
            last_obs[pid] = dt
        if desc in (BP_SYS, BP_DIA):
            bp[pid][dt]["s" if desc == BP_SYS else "d"] = r["VALUE"]
            continue
        c = LAB_MAP.get(desc)
        if c and r["VALUE"]:
            prev = labs[pid].get(c)
            if prev is None or dt >= prev[0]:
                labs[pid][c] = (dt, r["VALUE"])
    for pid, by_dt in bp.items():
        full = [(dt, x) for dt, x in by_dt.items() if "s" in x and "d" in x]
        if full:
            dt, x = max(full)
            labs[pid]["bp"] = (dt, f"{round(float(x['s']))}/{round(float(x['d']))}")

    # eligibility: alive adult with >=1 active chronic condition
    eligible = []
    for pid, p in patients.items():
        if p["DEATHDATE"] or pid not in last_obs:
            continue
        as_of = date.fromisoformat(_d(last_obs[pid]))
        age = (as_of - date.fromisoformat(p["BIRTHDATE"])).days / 365.25
        if age < 18:
            continue
        concepts = {condition_concept(clean_description(c["DESCRIPTION"])) for c in conds[pid]}
        if concepts & CHRONIC:
            eligible.append(pid)
    eligible.sort()
    rng = random.Random(seed)
    rng.shuffle(eligible)
    chosen = eligible[:n]

    records, idmap = [], {}
    for i, pid in enumerate(chosen, 1):
        p = patients[pid]
        as_of = _d(last_obs[pid])
        age = (date.fromisoformat(as_of) - date.fromisoformat(p["BIRTHDATE"])).days / 365.25
        used: set[str] = set()
        fields = [
            {"id": unique_id("demo.age_band", used), "kind": "demographic", "name": "age band", "value": age_band(age)},
            {"id": unique_id("demo.sex", used), "kind": "demographic", "name": "sex",
             "value": {"F": "female", "M": "male"}[p["GENDER"]]},
        ]
        # conditions
        seen, cands = set(), []
        for c in conds[pid]:
            name = clean_description(c["DESCRIPTION"])
            if cond_ex.search(c["DESCRIPTION"]) or name.lower() in seen:
                continue
            seen.add(name.lower())
            concept = condition_concept(name)
            pri = COND_PRIORITY.index(concept) if concept in COND_PRIORITY else len(COND_PRIORITY)
            cands.append((pri, c["START"], name, concept))
        cands.sort(key=lambda t: (t[0], t[1]))
        for _, start, name, concept in sorted(cands[:MAX_CONDITIONS], key=lambda t: t[1]):
            fields.append({"id": unique_id(f"cond.{concept or slug(name)}", used), "kind": "condition",
                           "concept": concept, "name": name, "value": name, "date": _d(start)})
        # medications
        seen, cands = set(), []
        for m in sorted(meds[pid], key=lambda m: m["START"], reverse=True):
            desc = m["DESCRIPTION"].strip()
            if med_ex.search(desc):
                continue
            concept = medication_concept(desc)
            key = concept or desc.lower()
            if key in seen:
                continue
            seen.add(key)
            cands.append((0 if concept else 1, m["START"], desc, concept))
        cands.sort(key=lambda t: (t[0], t[1]))
        for _, start, desc, concept in sorted(cands[:MAX_MEDS], key=lambda t: t[1]):
            fields.append({"id": unique_id(f"med.{concept or slug(desc)}", used), "kind": "medication",
                           "concept": concept, "concepts": medication_concepts(desc), "name": concept or desc,
                           "value": desc, "date": _d(start)})
        # labs
        have = labs[pid]
        order = [c for c in LAB_PREFERRED if c in have]
        order += [c for c in LAB_FALLBACK if c in have][: max(0, MAX_LABS - len(order))]
        for c in order[:MAX_LABS]:
            dt, raw = have[c]
            spec = v["labs"][c]
            val = raw if c == "bp" else round(float(raw), spec["decimals"])
            fields.append({"id": unique_id(f"lab.{c}", used), "kind": "lab", "concept": c, "name": spec["label"],
                           "value": val, "unit": spec["unit"], "date": _d(dt)})
        # allergies
        seen = set()
        for a in sorted(alls[pid], key=lambda a: a["START"]):
            name = clean_description(a["DESCRIPTION"])
            if name.lower() in seen or len(seen) >= MAX_ALLERGIES:
                continue
            seen.add(name.lower())
            fields.append({"id": unique_id(f"allergy.{slug(name)}", used), "kind": "allergy", "name": name,
                           "value": name, "category": (a.get("CATEGORY") or "").lower() or None})
        person_id = f"syn-{i:04d}"
        idmap[person_id] = pid
        records.append({"person_id": person_id, "source": "synthea", "as_of": as_of, "fields": fields})
    return records, {"eligible": len(eligible), "chosen": len(records), "idmap": idmap}
