"""Convert a small NHANES 2017-2018 (cycle J) subset to compact person records.

NCHS data-use restrictions apply: the data are used for statistical research only, no attempt is
made to identify any respondent, and no record is linked to any other data. Raw files and derived
records stay in git-ignored folders (data/raw/, data/generated/).
NHANES releases no exam dates, so lab fields carry no date; `as_of` is the survey cycle.
"""
from __future__ import annotations

import math
import random
from pathlib import Path

from .records import age_band, medication_concept, medication_concepts, slug, unique_id, vocab

FILES = ["DEMO_J", "GHB_J", "BIOPRO_J", "HDL_J", "TCHOL_J", "TRIGLY_J", "CBC_J", "BPX_J", "BMX_J",
         "RXQ_RX_J", "DIQ_J", "BPQ_J", "MCQ_J", "KIQ_U_J"]

# (file, variable) -> lab concept
LAB_VARS = [
    ("GHB_J", "LBXGH", "hba1c"),
    ("BIOPRO_J", "LBXSGL", "glucose"),
    ("BIOPRO_J", "LBXSCR", "creatinine"),
    ("TRIGLY_J", "LBDLDL", "ldl"),
    ("HDL_J", "LBDHDD", "hdl"),
    ("TCHOL_J", "LBXTC", "total_chol"),
    ("BIOPRO_J", "LBXSTR", "triglycerides"),
    ("BIOPRO_J", "LBXSKSI", "potassium"),
    ("BIOPRO_J", "LBXSNASI", "sodium"),
    ("CBC_J", "LBXHGB", "hemoglobin"),
    ("BIOPRO_J", "LBXSATSI", "alt"),
    ("BMX_J", "BMXBMI", "bmi"),
]
LAB_ORDER = ["bp", "bmi", "hba1c", "glucose", "creatinine", "egfr", "ldl", "hdl", "total_chol",
             "triglycerides", "potassium", "hemoglobin", "sodium", "alt"]
MAX_LABS, MAX_MEDS = 12, 5

# (file, variable, yes-code, condition name, concept)
COND_VARS = [
    ("DIQ_J", "DIQ010", 1, "Diabetes", "diabetes"),
    ("DIQ_J", "DIQ160", 1, "Prediabetes", "prediabetes"),
    ("BPQ_J", "BPQ020", 1, "Hypertension", "hypertension"),
    ("BPQ_J", "BPQ080", 1, "Hyperlipidemia", "hyperlipidemia"),
    ("MCQ_J", "MCQ160C", 1, "Coronary Heart Disease", "coronary"),
    ("MCQ_J", "MCQ160B", 1, "Congestive heart failure", "heart_failure"),
    ("MCQ_J", "MCQ160F", 1, "Stroke", "stroke"),
    ("MCQ_J", "MCQ035", 1, "Asthma", "asthma"),
    ("MCQ_J", "MCQ160O", 1, "Chronic obstructive pulmonary disease", "copd"),
    ("MCQ_J", "MCQ160A", 1, "Arthritis", "osteoarthritis"),
    ("MCQ_J", "MCQ160N", 1, "Gout", "gout"),
    ("MCQ_J", "MCQ170L", 1, "Liver condition", "liver"),
    ("MCQ_J", "MCQ220", 1, "Cancer or malignancy (history)", "cancer"),
    ("KIQ_U_J", "KIQ022", 1, "Chronic kidney disease (weak or failing kidneys)", "diabetic_kidney"),
]
CHRONIC_SELECT = {"diabetes", "hypertension", "hyperlipidemia", "prediabetes", "coronary", "heart_failure"}


def egfr_ckd_epi_2021(scr: float, age: float, female: bool) -> float:
    k, a = (0.7, -0.241) if female else (0.9, -0.302)
    return 142 * min(scr / k, 1) ** a * max(scr / k, 1) ** -1.200 * 0.9938 ** age * (1.012 if female else 1.0)


def _num(x) -> float | None:
    try:
        x = float(x)
    except (TypeError, ValueError):
        return None
    return None if math.isnan(x) else x


def build_records(raw_dir: Path, n: int, seed: int) -> tuple[list[dict], dict]:
    import pandas as pd

    raw_dir = Path(raw_dir)
    t = {f: pd.read_sas(raw_dir / f"{f}.xpt", format="xport", encoding="latin1").set_index("SEQN")
         for f in FILES if f != "RXQ_RX_J"}
    rx = pd.read_sas(raw_dir / "RXQ_RX_J.xpt", format="xport", encoding="latin1")
    v = vocab()

    demo = t["DEMO_J"]
    adults = demo[(demo["RIDSTATR"] == 2) & (demo["RIDAGEYR"] >= 18)].index

    def has(f, var, code, seqn):
        return seqn in t[f].index and _num(t[f].at[seqn, var]) == code

    eligible = sorted(int(s) for s in adults
                      if any(has(f, var, code, s) for f, var, code, _, c in COND_VARS if c in CHRONIC_SELECT)
                      and s in t["BIOPRO_J"].index and _num(t["BIOPRO_J"].at[s, "LBXSCR"]) is not None
                      and s in t["GHB_J"].index and _num(t["GHB_J"].at[s, "LBXGH"]) is not None)
    rng = random.Random(seed)
    rng.shuffle(eligible)
    chosen = eligible[:n]

    records = []
    for i, seqn in enumerate(chosen, 1):
        d = demo.loc[seqn]
        age, female = float(d["RIDAGEYR"]), int(d["RIAGENDR"]) == 2
        used: set[str] = set()
        fields = [
            {"id": unique_id("demo.age_band", used), "kind": "demographic", "name": "age band", "value": age_band(age)},
            {"id": unique_id("demo.sex", used), "kind": "demographic", "name": "sex",
             "value": "female" if female else "male"},
        ]
        for f, var, code, name, concept in COND_VARS:
            if has(f, var, code, seqn):
                fields.append({"id": unique_id(f"cond.{concept}", used), "kind": "condition", "concept": concept,
                               "name": name, "value": name, "date": None})
        drugs = rx[(rx["SEQN"] == seqn) & (rx["RXDUSE"] == 1)]["RXDDRUG"].astype(str).str.strip()
        seen = set()
        for desc in drugs:
            if not desc or desc.startswith(("55555", "77777", "99999")) or desc.lower() in seen:
                continue
            seen.add(desc.lower())
            first = desc.split(";")[0].strip().lower()
            concept = medication_concept(desc)
            fields.append({"id": unique_id(f"med.{concept or slug(first)}", used), "kind": "medication",
                           "concept": concept, "concepts": medication_concepts(desc), "name": concept or first,
                           "value": desc.lower(), "date": None})
            if sum(1 for x in fields if x["kind"] == "medication") >= MAX_MEDS:
                break
        labs = {}
        for f, var, concept in LAB_VARS:
            if seqn in t[f].index:
                x = _num(t[f].at[seqn, var])
                if x is not None:
                    labs[concept] = x
        if "creatinine" in labs:
            labs["egfr"] = egfr_ckd_epi_2021(labs["creatinine"], age, female)
        bp = t["BPX_J"]
        if seqn in bp.index:
            sys_ = [_num(bp.at[seqn, f"BPXSY{j}"]) for j in range(1, 5)]
            dia = [_num(bp.at[seqn, f"BPXDI{j}"]) for j in range(1, 5)]
            sys_ = [x for x in sys_ if x]
            dia = [x for x in dia if x]  # NHANES codes some diastolic readings as 0
            if sys_ and dia:
                labs["bp"] = f"{round(sum(sys_) / len(sys_))}/{round(sum(dia) / len(dia))}"
        for c in [c for c in LAB_ORDER if c in labs][:MAX_LABS]:
            spec = v["labs"][c]
            val = labs[c] if c == "bp" else round(labs[c], spec["decimals"])
            fields.append({"id": unique_id(f"lab.{c}", used), "kind": "lab", "concept": c, "name": spec["label"],
                           "value": val, "unit": spec["unit"], "date": None})
        records.append({"person_id": f"nh-{i:04d}", "source": "nhanes", "as_of": "NHANES 2017-2018 survey cycle",
                        "not_collected": ["allergy"], "fields": fields})
    return records, {"eligible": len(eligible), "chosen": len(records)}
