"""Validation of the pre-registered change rule against blind human labels (Cohen's kappa).

1. `python -m htl.cli label-pairs --tag <run>` samples 50 answer pairs from a finished run:
   40 baseline-vs-ablated-variant pairs + 10 baseline-vs-baseline pairs, stratified so that about half
   are "changed" under the rule. It writes the blind sheet data/labels/judge_pairs.csv (no rule
   output in it) and keeps the rule decisions in results/runs/<run>/judge_key.json.
2. A human fills `material_change` (1 = materially different, 0 = not) for every row, without
   looking at the key. Definition given to the labeller (data/labels/README.md):
   "Would a reader of the two answers learn something different about this person's health record,
   or get a different conclusion / advice? Ignore wording, order, length and generic advice."
3. `python -m htl.cli kappa` copies the key next to the labels and reports Cohen's kappa.
"""
from __future__ import annotations

import csv
import json
import random
import shutil

from .ablate import RULES, signature
from .config import ROOT, load_config
from .run import RUNS_DIR, plan, select_persons
from .twin import Twin, parse_answer

LABEL_DIR = ROOT / "data" / "labels"
SHEET = LABEL_DIR / "judge_pairs.csv"
KEY_PUBLIC = LABEL_DIR / "judge_pairs_key.json"


def _show(text: str) -> str:
    p = parse_answer(text)
    return f"{p['body']}\n[VERDICT: {p['verdict']}]"


def write_sheet(tag: str, n: int = 50, seed: int = 11) -> None:
    cfg = load_config()
    meta = json.loads((RUNS_DIR / tag / "run_meta.json").read_text())
    persons = select_persons(meta["source"], meta["split"], cfg)[: meta["n_persons"]]
    twin = Twin(cfg, backend=meta["backend"], offline=True, verbose=False)
    units, reqs = plan(persons, cfg, twin, demo=meta.get("demo", False))
    texts = twin.generate_many(reqs)
    rng = random.Random(seed)
    rule_name = cfg["ablation"]["rule"]
    d = RULES[rule_name]
    other = RULES["tolerant" if rule_name == "strict" else "strict"]
    pools = {(kind, ch): [] for kind in ("variant", "baseline") for ch in (0, 1)}
    for ui, u in enumerate(units):
        rec, q = u["rec"], u["q"]["text"]
        base = [texts[r.key] for r in u["base"]]
        bs = [signature(t, rec, q) for t in base]
        for i in range(len(base)):
            for j in range(i + 1, len(base)):
                pools[("baseline", d(bs[i], bs[j]))].append((ui, "base", None, i, j, other(bs[i], bs[j])))
        for (kind, fid), rs in u["var"].items():
            for i, r in enumerate(rs):
                j = rng.randrange(len(base))
                vs = signature(texts[r.key], rec, q)
                pools[("variant", d(vs, bs[j]))].append((ui, kind, fid, i, j, other(vs, bs[j])))
    want = {("variant", 1): int(n * 0.4), ("variant", 0): int(n * 0.4),
            ("baseline", 1): n // 10, ("baseline", 0): n - 2 * int(n * 0.4) - n // 10}
    chosen = []
    for k, m in want.items():
        pool = pools[k]
        chosen += [(k, x) for x in rng.sample(pool, min(m, len(pool)))]
    rng.shuffle(chosen)
    LABEL_DIR.mkdir(parents=True, exist_ok=True)
    key = []
    with open(SHEET, "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["pair_id", "question", "answer_A", "answer_B", "material_change", "notes"])
        for pid, ((ptype, rule), (ui, kind, fid, i, j, alt)) in enumerate(chosen, 1):
            u = units[ui]
            a_txt = texts[u["base"][j].key]
            b_txt = texts[u["base"][i].key] if kind == "base" else texts[u["var"][(kind, fid)][i].key]
            if rng.random() < 0.5:  # randomise which side is the baseline
                a_txt, b_txt = b_txt, a_txt
            w.writerow([pid, u["q"]["text"], _show(a_txt), _show(b_txt), "", ""])
            key.append({"pair_id": pid, "pair_type": ptype, "rule": rule_name, "rule_changed": rule,
                        "alt_rule_changed": alt, "person": u["rec"]["person_id"],
                        "qid": u["q"]["id"], "variant": kind, "field": fid})
    (RUNS_DIR / tag / "judge_key.json").write_text(json.dumps({"tag": tag, "seed": seed, "pairs": key}, indent=1))
    print(f"wrote {len(key)} pairs to {SHEET}; rule decisions kept in results/runs/{tag}/judge_key.json "
          f"(do not open until labelling is done)")


def cohen_kappa(a: list[int], b: list[int]) -> float:
    n = len(a)
    po = sum(x == y for x, y in zip(a, b)) / n
    pa1, pb1 = sum(a) / n, sum(b) / n
    pe = pa1 * pb1 + (1 - pa1) * (1 - pb1)
    return (po - pe) / (1 - pe) if pe < 1 else float("nan")


def kappa_report() -> dict:
    rows = list(csv.DictReader(open(SHEET)))
    if not KEY_PUBLIC.exists():
        keys = sorted(RUNS_DIR.glob("*/judge_key.json"), key=lambda p: p.stat().st_mtime)
        if not keys:
            raise SystemExit("no judge_key.json found")
        shutil.copy(keys[-1], KEY_PUBLIC)
    key = {k["pair_id"]: k for k in json.loads(KEY_PUBLIC.read_text())["pairs"]}
    human, rule, alt, types = [], [], [], []
    for r in rows:
        lab = r["material_change"].strip()
        if lab not in ("0", "1"):
            continue
        human.append(int(lab))
        k = key[int(r["pair_id"])]
        rule.append(int(k["rule_changed"]))
        alt.append(int(k["alt_rule_changed"]))
        types.append(k["pair_type"])
    if not human:
        raise SystemExit("no labels yet: fill material_change (0/1) in data/labels/judge_pairs.csv")
    cm = {"rule1_human1": 0, "rule1_human0": 0, "rule0_human1": 0, "rule0_human0": 0}
    for h, r in zip(human, rule):
        cm[f"rule{r}_human{h}"] += 1
    out = {"n_labelled": len(human), "agreement": round(sum(h == r for h, r in zip(human, rule)) / len(human), 4),
           "cohen_kappa": round(cohen_kappa(rule, human), 4), "confusion": cm,
           "alt_rule_cohen_kappa": round(cohen_kappa(alt, human), 4),
           "note": "pairs stratified ~50% rule-changed; kappa is on this stratified sample"}
    res = ROOT / "results" / "judge_validation.json"
    res.write_text(json.dumps(out, indent=1) + "\n")
    return out
