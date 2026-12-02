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
    S, T = RULES["strict"], RULES["tolerant"]
    # strata by (strict, tolerant) decision; tolerant=1 implies strict=1, so 3 strata per pair type
    pools = {(ptype, s_, t_): [] for ptype in ("variant", "baseline") for s_, t_ in ((1, 1), (1, 0), (0, 0))}
    for ui, u in enumerate(units):
        rec, q = u["rec"], u["q"]["text"]
        base = [texts[r.key] for r in u["base"]]
        bs = [signature(t, rec, q) for t in base]
        for i in range(len(base)):
            for j in range(i + 1, len(base)):
                pools[("baseline", S(bs[i], bs[j]), T(bs[i], bs[j]))].append((ui, "base", None, i, j))
        for (kind, fid), rs in u["var"].items():
            for i, r in enumerate(rs):
                j = rng.randrange(len(base))
                vs = signature(texts[r.key], rec, q)
                pools[("variant", S(vs, bs[j]), T(vs, bs[j]))].append((ui, kind, fid, i, j))
    nv, nb = int(n * 0.8), n - int(n * 0.8)
    want = {("variant", 1, 1): nv - 2 * (nv // 3), ("variant", 1, 0): nv // 3, ("variant", 0, 0): nv // 3,
            ("baseline", 1, 1): nb // 3, ("baseline", 1, 0): nb // 3, ("baseline", 0, 0): nb - 2 * (nb // 3)}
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
        for pid, ((ptype, s_dec, t_dec), (ui, kind, fid, i, j)) in enumerate(chosen, 1):
            u = units[ui]
            a_txt = texts[u["base"][j].key]
            b_txt = texts[u["base"][i].key] if kind == "base" else texts[u["var"][(kind, fid)][i].key]
            if rng.random() < 0.5:  # randomise which side is the baseline
                a_txt, b_txt = b_txt, a_txt
            w.writerow([pid, u["q"]["text"], _show(a_txt), _show(b_txt), "", ""])
            key.append({"pair_id": pid, "pair_type": ptype, "strict_changed": s_dec, "tolerant_changed": t_dec,
                        "person": u["rec"]["person_id"],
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
    human, dec = [], {"strict": [], "tolerant": []}
    for r in rows:
        lab = r["material_change"].strip()
        if lab not in ("0", "1"):
            continue
        human.append(int(lab))
        k = key[int(r["pair_id"])]
        for name in dec:
            dec[name].append(int(k[f"{name}_changed"]))
    if not human:
        raise SystemExit("no labels yet: fill material_change (0/1) in data/labels/judge_pairs.csv")
    out = {"n_labelled": len(human), "human_changed_rate": round(sum(human) / len(human), 4), "rules": {}}
    for name, d_ in dec.items():
        cm = {"rule1_human1": 0, "rule1_human0": 0, "rule0_human1": 0, "rule0_human0": 0}
        for h, r_ in zip(human, d_):
            cm[f"rule{r_}_human{h}"] += 1
        out["rules"][name] = {"cohen_kappa": round(cohen_kappa(d_, human), 4),
                              "agreement": round(sum(h == r_ for h, r_ in zip(human, d_)) / len(human), 4),
                              "confusion": cm}
    ks, kt = out["rules"]["strict"]["cohen_kappa"], out["rules"]["tolerant"]["cohen_kappa"]
    out["selected_rule"] = "strict" if ks > kt else "tolerant"  # PREREG amendment 2: higher kappa; tie -> tolerant
    out["selected_rule_adequate_kappa_ge_0.6"] = max(ks, kt) >= 0.6
    out["note"] = "pairs stratified by (strict, tolerant) decision; kappa is on this stratified sample"
    res = ROOT / "results" / "judge_validation.json"
    res.write_text(json.dumps(out, indent=1) + "\n")
    return out


# ---------------------------------------------------------------- second labeller (PREREG amendment 4)
SHEET2 = LABEL_DIR / "judge_pairs_labeller2.csv"
RESULT2 = ROOT / "results" / "judge_validation_labeller2.json"
_TEXT_COLS = ("pair_id", "question", "answer_A", "answer_B")


def _read_labels(path) -> tuple[list[dict], dict[int, int], int]:
    """Rows of a label sheet, {pair_id: 0/1} for valid labels, and the count of rows without one."""
    with open(path, newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    lab = {int(r["pair_id"]): int(r["material_change"].strip()) for r in rows
           if r["material_change"].strip() in ("0", "1")}
    return rows, lab, len(rows) - len(lab)


def _compare(a: dict[int, int], b: dict[int, int], names: tuple[str, str], n_boot: int = 2000,
             seed: int = 7) -> dict:
    """Cohen's kappa (95% percentile bootstrap CI over pairs), agreement and confusion on common pairs."""
    import numpy as np

    ids = sorted(set(a) & set(b))
    if not ids:
        return {"n": 0}
    x, y = np.array([a[i] for i in ids]), np.array([b[i] for i in ids])
    k = float(cohen_kappa(x.tolist(), y.tolist()))
    rng = np.random.default_rng(seed)
    boots = [float(cohen_kappa(x[s].tolist(), y[s].tolist())) for s in rng.integers(0, len(ids), size=(n_boot, len(ids)))]
    boots = [v for v in boots if v == v]  # drop nan (resamples with no variation)
    ci = [round(float(np.percentile(boots, 2.5)), 4), round(float(np.percentile(boots, 97.5)), 4)] if boots else None
    na, nb = names
    conf = {f"{na}{i}_{nb}{j}": int(((x == i) & (y == j)).sum()) for i in (1, 0) for j in (1, 0)}
    return {"n": len(ids), "cohen_kappa": {"value": round(k, 4) if k == k else None, "ci95": ci},
            "agreement": round(float((x == y).mean()), 4), "confusion": conf}


def kappa2_report(sheet2=SHEET2, sheet1=SHEET, key_path=KEY_PUBLIC, out=RESULT2,
                  n_boot: int = 2000, seed: int = 7) -> dict:
    """PREREG amendment 4: second labeller vs both rules and vs labeller 1. Validation only: the
    primary rule (judge_validation.json, amendment 2) is never re-selected from these labels."""
    rows2, lab2, miss2 = _read_labels(sheet2)
    rows1, lab1, _ = _read_labels(sheet1)
    if [[r[c] for c in _TEXT_COLS] for r in rows2] != [[r[c] for c in _TEXT_COLS] for r in rows1]:
        raise SystemExit(f"{sheet2} does not hold the same pairs (ids, questions, answers) as {sheet1}; not scored")
    if not lab2:
        raise SystemExit(f"no labels yet: fill material_change (0/1) in {sheet2}")
    key = {k["pair_id"]: k for k in json.loads(open(key_path).read())["pairs"]}
    rule = {name: {pid: int(k[f"{name}_changed"]) for pid, k in key.items()} for name in ("strict", "tolerant")}
    res = {"labeller": "labeller 2", "n_rows": len(rows2), "n_labelled": len(lab2), "n_excluded_not_0_or_1": miss2,
           "human_changed_rate": round(sum(lab2.values()) / len(lab2), 4),
           "labeller2_vs_rule": {r: _compare(rule[r], lab2, ("rule", "l2_"), n_boot, seed) for r in rule},
           "labeller2_vs_labeller1": _compare(lab1, lab2, ("l1_", "l2_"), n_boot, seed),
           "labeller1_vs_rule": {r: _compare(rule[r], lab1, ("rule", "l1_"), n_boot, seed) for r in rule}}
    ks = res["labeller2_vs_rule"]["strict"]["cohen_kappa"]["value"]
    res["strict_adequacy_confirmed_by_labeller2_kappa_ge_0.6"] = bool(ks is not None and ks >= 0.6)
    res["primary_rule"] = "strict (unchanged: these labels are validation only, PREREG amendment 4)"
    res["note"] = ("pairs stratified by (strict, tolerant) decision; kappa describes this sample. "
                   "CIs: percentile bootstrap over pairs, 2000 resamples, seed 7")
    out.write_text(json.dumps(res, indent=1) + "\n")
    return res
