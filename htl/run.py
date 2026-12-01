"""Evaluation runner: plan all twin calls for a split, generate (cache-first), compute ground truth + ledgers."""
from __future__ import annotations

import hashlib
import json
import sys
from pathlib import Path

from .ablate import TAU_GRID, field_stats, label_instability, signature, variants
from .config import ROOT
from .ledger import build_ledger
from .questions import TYPES, assign_questions, load_questions
from .records import load_records
from .splits import split_persons
from .twin import Twin

RUNS_DIR = ROOT / "results" / "runs"


def load_source(source: str) -> list[dict]:
    gen = ROOT / "data" / "generated" / f"{source}_records.jsonl"
    if gen.exists():
        return load_records(gen)
    if source == "synthea":  # fall back to the committed 20-person sample
        return load_records(ROOT / "data" / "sample")
    raise SystemExit(f"{gen} not found: run `make data` first")


def select_persons(source: str, split: str, cfg: dict) -> list[dict]:
    recs = load_source(source)
    if split == "sample" and source == "synthea" and len(recs) == 20:
        return recs
    ids = split_persons([r["person_id"] for r in recs], cfg, source)[split]
    by = {r["person_id"]: r for r in recs}
    return [by[i] for i in ids if i in by]


def demo_questions(rec: dict, idx: int, cfg: dict) -> list[dict]:
    """Demo subset: one assigned question per person, cycling through the four types."""
    qs = assign_questions(rec, cfg["questions"]["per_type"], cfg["questions"]["seed"])
    want = TYPES[idx % 4]
    return [q for q in qs if q["type"] == want][:1]


def plan(persons: list[dict], cfg: dict, twin: Twin, demo: bool = False):
    a = cfg["ablation"]
    k = a["k"]
    units, reqs = [], []
    for idx, rec in enumerate(persons):
        qs = demo_questions(rec, idx, cfg) if demo else assign_questions(
            rec, cfg["questions"]["per_type"], cfg["questions"]["seed"])
        vlist = variants(rec, a["perturb"], a["max_fields"])
        for q in qs:
            meta = {"person": rec["person_id"], "qid": q["id"]}
            base = [twin.request(rec, q["text"], i, **meta, variant="base", field=None) for i in range(k)]
            # placebo: the unchanged record asked k more times (sample indices k..2k-1) -> null distribution
            placebo = [twin.request(rec, q["text"], i, **meta, variant="placebo", field=None) for i in range(k, 2 * k)]
            var = {(kind, fid): [twin.request(vrec, q["text"], i, **meta, variant=kind, field=fid) for i in range(k)]
                   for kind, fid, vrec in vlist}
            units.append({"rec": rec, "q": q, "base": base, "var": var, "placebo": placebo})
            reqs.extend(base)
            reqs.extend(placebo)
            for rs in var.values():
                reqs.extend(rs)
    return units, reqs


def evaluate_unit(u: dict, texts: dict[str, str], cfg: dict) -> dict:
    a = cfg["ablation"]
    rec, q = u["rec"], u["q"]
    base_txt = [texts[r.key] for r in u["base"]]
    base_sigs = [signature(t, rec, q["text"]) for t in base_txt]
    var_sigs = {key: [signature(texts[r.key], rec, q["text"]) for r in rs] for key, rs in u["var"].items()}
    rule = a["rule"]
    alt = "tolerant" if rule == "strict" else "strict"
    stats = field_stats(base_sigs, var_sigs, a["tau"], rule=rule)
    for kk in a["k_grid"]:
        if kk < a["k"]:
            sk = field_stats(base_sigs, var_sigs, a["tau"], k=kk, rule=rule)
            for fid, s in sk.items():
                stats[fid][f"excess_max_k{kk}"] = s["excess_max"]
    sa = field_stats(base_sigs, var_sigs, a["tau"], rule=alt)
    for fid, s in sa.items():
        stats[fid]["excess_max_alt"] = s["excess_max"]
        stats[fid]["d0_alt"] = s["d0"]
    pl_sigs = [signature(texts[r.key], rec, q["text"]) for r in u["placebo"]]
    placebo = {}
    for name, rl in (("primary", rule), ("alt", alt)):
        ps = field_stats(base_sigs, {("remove", "__placebo__"): pl_sigs}, a["tau"], rule=rl)["__placebo__"]
        placebo[f"excess_{name}"] = ps["excess_max"]
    for kk in a["k_grid"]:
        if kk < a["k"]:
            ps = field_stats(base_sigs, {("remove", "__placebo__"): pl_sigs}, a["tau"], k=kk, rule=rule)
            placebo[f"excess_k{kk}"] = ps["__placebo__"]["excess_max"]
    inst = label_instability(base_sigs, var_sigs, a["tau"], rule=rule, taus=TAU_GRID,
                             seed=int(hashlib.sha256((rec["person_id"] + q["id"]).encode()).hexdigest()[:8], 16))
    kinds = {f["id"]: f["kind"] for f in rec["fields"]}
    for fid in stats:
        stats[fid]["instability"] = inst[fid][a["tau"]]
        stats[fid]["instability_by_tau"] = {f"{t:.1f}": v for t, v in inst[fid].items()}
        stats[fid]["kind"] = kinds[fid]
    answers = []
    for i, t in enumerate(base_txt):
        lg = build_ledger(t, rec, q["text"])
        answers.append({"sample": i, "text": t, "verdict": lg["verdict"], "has_footer": lg["has_footer"],
                        "invalid_citations": lg["invalid_citations"],
                        "ledger": [{k: e[k] for k in ("field_id", "kind", "revealed", "revealed_certain", "mentioned",
                                                       "cited_by_twin", "confidence")} for e in lg["entries"]]})
    return {"person_id": rec["person_id"], "source": rec["source"], "qid": q["id"], "qtype": q["type"],
            "question": q["text"], "minimal_disclosure": q.get("minimal_disclosure"),
            "n_fields": len(rec["fields"]), "d0": next(iter(stats.values()))["d0"] if stats else 0.0,
            "fields": stats, "placebo": placebo, "answers": answers}


def run(source: str, split: str, cfg: dict, tag: str | None = None, backend: str | None = None,
        offline: bool = False, demo: bool = False, limit: int | None = None, model: str | None = None) -> Path:
    persons = select_persons(source, split, cfg)
    if limit:
        persons = persons[:limit]
    twin = Twin(cfg, backend=backend, offline=offline, model=model)
    units, reqs = plan(persons, cfg, twin, demo=demo)
    print(f"[run] {source}/{split}: {len(persons)} persons, {len(units)} person-question units, "
          f"{len(reqs)} twin calls planned ({twin.backend}:{twin.model}, k={cfg['ablation']['k']})", file=sys.stderr)
    texts = twin.generate_many(reqs)
    tag = tag or f"{source}_{split}_{twin.backend}"
    out = RUNS_DIR / tag
    out.mkdir(parents=True, exist_ok=True)
    with open(out / "units.jsonl", "w") as f:
        for u in units:
            f.write(json.dumps(evaluate_unit(u, texts, cfg), sort_keys=True) + "\n")
    meta = {"source": source, "split": split, "backend": twin.backend, "model": twin.model,
            "n_persons": len(persons), "n_units": len(units), "n_calls": len(reqs), "demo": demo,
            "k": cfg["ablation"]["k"], "tau": cfg["ablation"]["tau"], "rule": cfg["ablation"]["rule"],
            "questions_version": 1, "spent_usd_total": round(twin.budget.spent, 4)}
    (out / "run_meta.json").write_text(json.dumps(meta, indent=1))
    print(f"[run] wrote {out / 'units.jsonl'}", file=sys.stderr)
    return out


def load_units(tag: str) -> tuple[list[dict], dict]:
    d = RUNS_DIR / tag
    with open(d / "units.jsonl") as f:
        units = [json.loads(line) for line in f if line.strip()]
    return units, json.loads((d / "run_meta.json").read_text())


__all__ = ["run", "load_units", "plan", "select_persons", "load_questions"]
