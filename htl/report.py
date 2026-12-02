"""Write results/metrics.json and results/numbers_map.md from finished runs.

Every number reported anywhere (README, proposal, video) must have an entry in numbers_map.md,
which maps it to the command and output key that produced it.
"""
from __future__ import annotations

import json
from datetime import datetime, timezone

from .config import ROOT, load_config
from .metrics import all_metrics
from .run import RUNS_DIR, load_units

METRICS = ROOT / "results" / "metrics.json"
NUMBERS_MAP = ROOT / "results" / "numbers_map.md"
COST = ROOT / "results" / "cost_summary.json"


def _flatten(d, prefix=""):
    for k, v in d.items():
        key = f"{prefix}.{k}" if prefix else str(k)
        if isinstance(v, dict) and not ("value" in v and "ci95" in v):
            yield from _flatten(v, key)
        else:
            yield key, v


def _tag_arg(tag: str, m: dict) -> str:
    default = f"{m['source']}_{m['split']}_{m['backend']}"
    return "" if tag == default or "__" in tag else f" --tag {tag}"


def cost_summary() -> dict:
    from .twin import RUNLOG, read_jsonl

    out = {"total_usd": 0.0, "calls": 0, "by_backend_model": {}}
    for r in read_jsonl(RUNLOG) if RUNLOG.exists() else []:
        k = f"{r['backend']}:{r['model']}"
        b = out["by_backend_model"].setdefault(k, {"usd": 0.0, "calls": 0, "input_tokens": 0, "output_tokens": 0})
        b["usd"] += r.get("cost_usd", 0.0)
        b["calls"] += 1
        b["input_tokens"] += r.get("input_tokens", 0)
        b["output_tokens"] += r.get("output_tokens", 0)
        out["total_usd"] += r.get("cost_usd", 0.0)
        out["calls"] += 1
    out["total_usd"] = round(out["total_usd"], 4)
    for b in out["by_backend_model"].values():
        b["usd"] = round(b["usd"], 4)
    return out


def report(tags: list[str] | None = None) -> dict:
    cfg = load_config()
    if not tags:
        tags = sorted(p.name for p in RUNS_DIR.iterdir() if (p / "units.jsonl").exists()
                      and not p.name.startswith(("pilot", "dev", "demo")))
    allm = {"generated": datetime.now(timezone.utc).isoformat(timespec="seconds"), "runs": {}}
    for tag in tags:
        units, meta = load_units(tag)
        allm["runs"][tag] = {"meta": meta, "metrics": all_metrics(units, cfg)}
    # cross-model comparison (amendment 3): the Haiku eval run restricted to the replication persons/units
    if "synthea_replication_sonnet" in allm["runs"] and (RUNS_DIR / "synthea_eval_anthropic").exists():
        rep, _ = load_units("synthea_replication_sonnet")
        keys = {(u["person_id"], u["qid"]) for u in rep}
        hu, hmeta = load_units("synthea_eval_anthropic")
        sub = [u for u in hu if (u["person_id"], u["qid"]) in keys]
        meta = dict(hmeta, n_persons=len({u["person_id"] for u in sub}), n_units=len(sub),
                    note="Haiku eval units restricted to the Sonnet replication persons and questions")
        allm["runs"]["synthea_eval_anthropic__replication_subset"] = {"meta": meta, "metrics": all_metrics(sub, cfg)}
        # amendment 3 sensitivity: Sonnet units scored with the Haiku eval run's calibrated thresholds
        from .metrics import ledger_metrics

        hm = allm["runs"]["synthea_eval_anthropic"]["metrics"] if "synthea_eval_anthropic" in allm["runs"] else None
        if hm:
            sm = allm["runs"]["synthea_replication_sonnet"]["metrics"]
            prim = allm["runs"]["synthea_replication_sonnet"]["meta"].get("rule", "tolerant")
            alt = "strict" if prim == "tolerant" else "tolerant"
            for name, tau, k in ((prim, hm["tau_primary"], None), (alt, hm["tau_alt_rule"], "alt")):
                lm = ledger_metrics(rep, tau, k, cfg["bootstrap"]["n"], cfg["bootstrap"]["seed"],
                                    variants=["hybrid", "selfcite", "trace"])
                sm["sensitivity"][f"haiku_eval_tau_{name}"] = {
                    v: {x: lm[v][x]["value"] for x in ("precision", "recall", "f1", "false_reassurance_rate")} for v in lm}
    cs = cost_summary()
    allm["cost"] = cs
    METRICS.write_text(json.dumps(allm, indent=1, sort_keys=True) + "\n")
    COST.write_text(json.dumps(cs, indent=1, sort_keys=True) + "\n")
    lines = ["# numbers_map", "",
             "Every number in README / proposal / video must appear here. Each row: the key in",
             "`results/metrics.json`, its value (95% bootstrap CI over persons), and how it was produced.",
             "", f"Generated {allm['generated']} by `make eval` → `python -m htl.cli report` "
             "(`htl/report.py` → `htl/metrics.py:all_metrics`).", ""]
    for tag, r in allm["runs"].items():
        m = r["meta"]
        lines += [f"## run `{tag}`", "",
                  f"Produced by `python -m htl.cli eval --source {m['source']} --split {m['split']}"
                  f"{' --model ' + m['model'] if m['model'] != cfg['twin']['anthropic']['model'] else ''}"
                  f"{_tag_arg(tag, m)}` "
                  f"(backend {m['backend']}, model `{m['model']}`, {m['n_persons']} persons, {m['n_units']} units, "
                  f"k={m['k']}, tau={m['tau']}); units in `results/runs/{tag}/units.jsonl`."
                  + (f" {m['note']}." if m.get("note") else ""), "",
                  "| key (results/metrics.json → runs." + tag + ".metrics.…) | value | 95% CI |", "|---|---|---|"]
        for key, v in _flatten(r["metrics"]):
            if isinstance(v, dict) and "value" in v:
                lines.append(f"| `{key}` | {v['value']} | {v['ci95'][0]} – {v['ci95'][1]} |")
            elif isinstance(v, (int, float)) or v is None:
                lines.append(f"| `{key}` | {v} | – |")
        lines.append("")
    for fname, cmd, fn, sheet, title in (
            ("judge_validation.json", "kappa", "kappa_report", "judge_pairs.csv", "judge validation"),
            ("judge_validation_labeller2.json", "kappa2", "kappa2_report", "judge_pairs_labeller2.csv",
             "judge validation, second labeller (validation only, PREREG amendment 4)")):
        jv = ROOT / "results" / fname
        if not jv.exists():
            continue
        j = json.loads(jv.read_text())
        lines += [f"## {title}", "",
                  f"Produced by `python -m htl.cli {cmd}` (`htl/judge_validation.py:{fn}`) from the blind labels in "
                  f"`data/labels/{sheet}` and the rule decisions in `data/labels/judge_pairs_key.json`; "
                  f"keys refer to `results/{fname}`. " + j.get("note", ""), "",
                  f"| key (results/{fname} → …) | value | 95% CI |", "|---|---|---|"]
        for key, v in _flatten(j):
            if isinstance(v, dict) and "ci95" in v:
                ci = " – ".join(map(str, v["ci95"])) if v["ci95"] else "–"
                lines.append(f"| `{key}` | {v['value']} | {ci} |")
            elif isinstance(v, (int, float, str, bool)) and key != "note":
                lines.append(f"| `{key}` | {v} | – |")
        lines.append("")
    for pj in sorted((ROOT / "results" / "pilots").glob("*.json")):
        j = json.loads(pj.read_text())
        lines += [f"## exploratory pilot `{pj.stem}` (PREREG amendment 5; not confirmatory)", "",
                  "Produced by "
                  + ("`python -m htl.cli eval --source synthea --split pilot3 --backend mlx --tag pilot_p3_mlx` "
                     "(local model, US$0; `--offline` re-runs it from the cache), then "
                     if pj.stem.startswith("p3") else "")
                  + f"`python -m htl.cli pilot-{pj.stem.split('_')[0]}` (`htl/pilots.py`); keys refer to "
                  f"`results/pilots/{pj.name}`. CIs: percentile bootstrap over persons (2000, seed 7).", "",
                  f"| key (results/pilots/{pj.name} → …) | value | 95% CI |", "|---|---|---|"]
        for key, v in _flatten(j):
            if isinstance(v, dict) and "ci95" in v:
                ci = " – ".join(map(str, v["ci95"])) if v["ci95"] else "–"
                lines.append(f"| `{key}` | {v['value']} | {ci} |")
            elif isinstance(v, (int, float, bool)):
                lines.append(f"| `{key}` | {v} | – |")
        lines.append("")
    lines += ["## cost", "", f"`cost.total_usd` = {cs['total_usd']} (all model calls logged in results/runlog.jsonl; "
              "written by `htl/report.py:cost_summary`).", ""]
    NUMBERS_MAP.write_text("\n".join(lines) + "\n")
    return allm
