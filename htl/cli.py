"""Command line: python -m htl.cli <command> [options]

  eval         run twin + ablation + ledgers for a source/split (cache-first, budget-limited)
  report       write results/metrics.json, results/numbers_map.md, results/cost_summary.json
  demo         offline demo on data/sample + results/cache/demo_responses.jsonl
  show         print one answer's ledger table from a finished run
  export-demo  copy the demo subset of cached responses into results/cache/demo_responses.jsonl
  label-pairs  write the blind judge-validation sheet (50 answer pairs) for human labelling
  kappa        Cohen's kappa of the change rule vs the human labels
  pilot-p2     PREREG amendment 5 pilot: label stability (two k=10 reference runs, 20 persons)
  pilot-p1     PREREG amendment 5 pilot: suspect-then-verify ledger (Q2/Q3, verdict re-asks)
  pilot-p3     PREREG amendment 5 pilot: score the local-model run pilot_p3_mlx next to Haiku (no model calls)
  kappa2       second labeller vs both rules and vs labeller 1 (validation only, PREREG amendment 4)
  budget       show spend so far vs the configured budget
  estimate     projected cost of a planned run from actual logged token counts
  readme       regenerate the README results section from results/metrics.json
"""
from __future__ import annotations

import argparse
import json
import sys
import time

from .config import ROOT, load_config


def cmd_eval(a):
    from .run import run

    run(a.source, a.split, load_config(), tag=a.tag, backend=a.backend, offline=a.offline, limit=a.limit,
        model=a.model)


def cmd_estimate(a):
    """Projected cost of a planned run from ACTUAL logged token counts (no model calls)."""
    from .run import plan, select_persons
    from .twin import Twin

    cfg = load_config()
    twin = Twin(cfg, backend="anthropic", offline=True, verbose=False, model=a.model)
    persons = select_persons(a.source, a.split, cfg)[: a.limit or None]
    _, reqs = plan(persons, cfg, twin)
    todo = [r for r in {r.key: r for r in reqs}.values() if twin.cache.get(r.key) is None]
    obs = twin.budget.observed_per_call()
    if obs is None:
        sys.exit("not enough logged Anthropic calls to estimate from actual token counts")
    mi, mo = obs
    p = cfg["budget"]["pricing_usd_per_mtok"][twin.model]
    disc = cfg["budget"]["batch_discount"]
    exp = len(todo) * (mi * p["input"] + mo * p["output"]) / 1e6 * disc
    hi = len(todo) * (mi * 1.1 * p["input"] + min(1.5 * mo, twin.bcfg["max_tokens"]) * p["output"]) / 1e6 * disc
    worst = len(todo) * (mi * 1.1 * p["input"] + twin.bcfg["max_tokens"] * p["output"]) / 1e6 * disc
    spent, cap = twin.budget.spent, cfg["budget"]["max_usd"]
    print(json.dumps({"model": twin.model, "persons": len(persons), "calls_to_make": len(todo),
                      "observed_mean_input_tokens": round(mi, 1), "observed_mean_output_tokens": round(mo, 1),
                      "batch_usd_expected": round(exp, 2), "batch_usd_high (in x1.1, out x1.5)": round(hi, 2),
                      "batch_usd_worst_case (out = max_tokens)": round(worst, 2),
                      "spent_so_far": round(spent, 2), "cap": cap,
                      "fits_cap_expected": spent + exp <= cap, "fits_cap_high": spent + hi <= cap}, indent=1))


def cmd_report(a):
    from .report import report

    m = report(a.tags or None)
    for tag, r in m["runs"].items():
        _print_headline(tag, r["metrics"])
    print(f"\ncost so far: ${m['cost']['total_usd']:.2f}  → results/metrics.json, results/numbers_map.md")


def _fmt(x):
    return f"{x['value']:.3f} [{x['ci95'][0]:.3f}, {x['ci95'][1]:.3f}]"


def _print_headline(tag, m):
    print(f"\n=== {tag}: {m['n_persons']} persons, {m['n_units']} person-question units, {m['n_answers']} answers")
    print(f"{'ledger':<16} {'precision':<24} {'recall':<24} {'F1':<24} {'false-reassurance':<24}")
    for v, r in m["ledger"].items():
        print(f"{v:<16} {_fmt(r['precision']):<24} {_fmt(r['recall']):<24} {_fmt(r['f1']):<24} "
              f"{_fmt(r['false_reassurance_rate']):<24}")
    print("disclosure (share of answers revealing >= 1 record field):")
    for t, r in m["disclosure"].items():
        extra = ""
        if "unnecessary_disclosure_rate" in r:
            extra = f"   unnecessary clinical disclosure (Q4, none needed): {_fmt(r['unnecessary_disclosure_rate'])}"
        print(f"  {t:<4} {_fmt(r['any_revealed_rate'])}  mean fields {r['mean_fields_revealed']['value']:.2f}{extra}")
    f = m["flip"]
    print(f"flip: baseline disagreement D0 mean {f['baseline_disagreement_d0']['mean']:.3f}; "
          f"USED-label instability mean {f['label_instability_mean']:.3f}; "
          f"share of USED labels unstable (>0.2) {f['share_used_labels_unstable_gt_0.2']}")


def _primary_tau(cfg, tag="synthea_eval_anthropic"):
    """Calibrated per-type thresholds from results/metrics.json (main run), else the pre-registered tau."""
    mpath = ROOT / "results" / "metrics.json"
    if mpath.exists():
        runs = json.loads(mpath.read_text()).get("runs", {})
        if tag in runs:
            return runs[tag]["metrics"]["tau_primary"]
    return cfg["ablation"]["tau"]


def cmd_show(a):
    from .ledger import build_ledger
    from .records import load_records
    from .run import RUNS_DIR, load_source
    from .view import answer_block, ledger_table

    units = [json.loads(line) for line in open(RUNS_DIR / a.tag / "units.jsonl")]
    u = next(x for x in units if x["person_id"] == a.person and (a.question is None or x["qid"] == a.question))
    recs = {r["person_id"]: r for r in (load_source(u["source"]) if u["source"] != "synthea" or not a.sample
                                        else load_records(ROOT / "data" / "sample"))}
    rec = recs[u["person_id"]]
    from .metrics import apply_tau

    tau = _primary_tau(load_config())
    apply_tau(u, tau)
    print(f"USED threshold: {tau}\n")
    ans = u["answers"][a.answer]
    lg = build_ledger(ans["text"], rec, u["question"])
    print(answer_block(u["question"], lg["body"], lg["verdict"]))
    print()
    print(ledger_table(lg, rec, u["fields"]))


def cmd_demo(a):
    """Offline demo: sample persons + cached responses; prints one ledger and the headline metrics."""
    from .ledger import build_ledger
    from .metrics import ledger_metrics, disclosure_metrics
    from .records import load_records
    from .run import evaluate_unit, plan
    from .twin import Twin, DEMO_CACHE
    from .view import answer_block, ledger_table

    t0 = time.time()
    cfg = load_config()
    if not DEMO_CACHE.exists():
        sys.exit(f"{DEMO_CACHE} missing (it ships with the repo; re-clone or run `python -m htl.cli export-demo`).")
    recs = load_records(ROOT / "data" / "sample")
    twin = Twin(cfg, offline=True, verbose=False)
    units, reqs = plan(recs, cfg, twin, demo=True)
    texts = twin.generate_many(reqs)
    print(f"health-twin-ledger demo — offline, {len(recs)} synthetic persons (Synthea), "
          f"{len(reqs)} cached twin answers ({twin.backend}:{twin.model}), k={cfg['ablation']['k']}\n")
    from .metrics import apply_tau

    tau = _primary_tau(cfg)
    res = [apply_tau(evaluate_unit(u, texts, cfg), tau) for u in units]
    # pick the example: first unit with a false-reassurance miss if any, else the first unit
    pick = 0
    for i, r in enumerate(res):
        truth = {f for f, s in r["fields"].items() if s["used"]}
        lg0 = {e["field_id"] for e in r["answers"][0]["ledger"]}
        if truth - lg0 and r["qtype"] in ("Q2", "Q3"):
            pick = i
            break
    u, r = units[pick], res[pick]
    rec = u["rec"]
    lg = build_ledger(r["answers"][0]["text"], rec, u["q"]["text"])
    print(f"Example: person {rec['person_id']}, question type {r['qtype']}")
    print(answer_block(u["q"]["text"], lg["body"], lg["verdict"]))
    print("\nLedger for this answer (computed from the answer + the person's own record only),")
    print("with the ablation ground truth (re-asked k times with each field removed / perturbed):\n")
    print(ledger_table(lg, rec, r["fields"]))
    print(f"(USED threshold per question type: {tau})")
    lm = ledger_metrics(res, tau, None, 500, cfg["bootstrap"]["seed"],
                        variants=["trace", "selfcite", "hybrid"])
    dm = disclosure_metrics(res, 500, cfg["bootstrap"]["seed"])
    print(f"\nDemo-subset metrics ({len(res)} answers-sets; small n, CIs are wide):")
    for v, x in lm.items():
        print(f"  {v:<9} precision {_fmt(x['precision'])}  recall {_fmt(x['recall'])}  "
              f"false-reassurance {_fmt(x['false_reassurance_rate'])}")
    print(f"  any field revealed: {_fmt(dm['all']['any_revealed_rate'])}")
    mpath = ROOT / "results" / "metrics.json"
    if mpath.exists():
        m = json.loads(mpath.read_text())
        print("\nHeadline metrics from the full evaluation (results/metrics.json; see results/numbers_map.md):")
        for tag, rr in m["runs"].items():
            _print_headline(tag, rr["metrics"])
    print(f"\ndemo finished in {time.time() - t0:.1f} s")


def cmd_export_demo(a):
    from .records import load_records
    from .run import plan
    from .twin import DEMO_CACHE, Twin

    cfg = load_config()
    recs = load_records(ROOT / "data" / "sample")
    twin = Twin(cfg, offline=True, verbose=False)
    _, reqs = plan(recs, cfg, twin, demo=True)
    rows = []
    for r in reqs:
        hit = twin.cache.get(r.key)
        if hit is None:
            sys.exit(f"missing cached response for {r.meta}; run the evaluation first")
        rows.append({"key": r.key, "backend": hit["backend"], "model": hit["model"], "sample": hit["sample"],
                     "text": hit["text"], "stop_reason": hit.get("stop_reason")})
    uniq = {x["key"]: x for x in rows}
    with open(DEMO_CACHE, "w") as f:
        for x in sorted(uniq.values(), key=lambda x: x["key"]):
            f.write(json.dumps(x, sort_keys=True) + "\n")
    print(f"wrote {len(uniq)} responses to {DEMO_CACHE} ({DEMO_CACHE.stat().st_size / 1e6:.2f} MB)")


def cmd_label_pairs(a):
    from .judge_validation import write_sheet

    write_sheet(a.tag, n=a.n, seed=a.seed)


def cmd_pilot(a):
    from . import pilots

    fn = {"pilot-p1": pilots.p1, "pilot-p2": pilots.p2}[a.cmd]
    print(json.dumps(fn(offline=a.offline, backend=a.backend), indent=1))


def cmd_pilot_p3(a):
    from . import pilots

    r = pilots.p3()
    print(json.dumps({k: r[k] for k in ("local_model", "persons_planned", "persons_evaluated", "persons")}, indent=1))
    print(f"written to {pilots.PILOT_DIR / 'p3_second_family.json'}")


def cmd_kappa2(a):
    from .judge_validation import kappa2_report

    print(json.dumps(kappa2_report(), indent=1))


def cmd_kappa(a):
    from .judge_validation import kappa_report

    print(json.dumps(kappa_report(), indent=1))


def cmd_readme(a):
    from .readme_results import update_readme

    update_readme()


def cmd_budget(a):
    from .report import cost_summary

    cfg = load_config()
    cs = cost_summary()
    print(json.dumps(cs, indent=1))
    print(f"budget: ${cs['total_usd']:.2f} of ${cfg['budget']['max_usd']:.2f} used")


def main(argv=None):
    ap = argparse.ArgumentParser(prog="htl", description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sp = ap.add_subparsers(dest="cmd", required=True)
    e = sp.add_parser("eval")
    e.add_argument("--source", default="synthea", choices=["synthea", "nhanes"])
    e.add_argument("--split", default="eval")
    e.add_argument("--tag")
    e.add_argument("--backend", choices=["anthropic", "mlx", "ollama", "mock"])
    e.add_argument("--offline", action="store_true", help="serve only from cache; never call a model")
    e.add_argument("--limit", type=int, help="first N persons only (debugging)")
    e.add_argument("--model", help="override the backend model (e.g. claude-sonnet-5-5)")
    e.set_defaults(fn=cmd_eval)
    es = sp.add_parser("estimate")
    es.add_argument("--source", default="synthea", choices=["synthea", "nhanes"])
    es.add_argument("--split", default="sample")
    es.add_argument("--model", default="claude-sonnet-5-5")
    es.add_argument("--limit", type=int)
    es.set_defaults(fn=cmd_estimate)
    r = sp.add_parser("report")
    r.add_argument("tags", nargs="*")
    r.set_defaults(fn=cmd_report)
    sp.add_parser("demo").set_defaults(fn=cmd_demo)
    s = sp.add_parser("show")
    s.add_argument("--tag", required=True)
    s.add_argument("--person", required=True)
    s.add_argument("--question")
    s.add_argument("--answer", type=int, default=0)
    s.add_argument("--sample", action="store_true")
    s.set_defaults(fn=cmd_show)
    sp.add_parser("export-demo").set_defaults(fn=cmd_export_demo)
    lp = sp.add_parser("label-pairs")
    lp.add_argument("--tag", required=True)
    lp.add_argument("--n", type=int, default=50)
    lp.add_argument("--seed", type=int, default=11)
    lp.set_defaults(fn=cmd_label_pairs)
    sp.add_parser("kappa").set_defaults(fn=cmd_kappa)
    sp.add_parser("kappa2").set_defaults(fn=cmd_kappa2)
    for name in ("pilot-p1", "pilot-p2"):
        pp = sp.add_parser(name)
        pp.add_argument("--offline", action="store_true")
        pp.add_argument("--backend", choices=["anthropic", "mock"])
        pp.set_defaults(fn=cmd_pilot, cmd=name)
    sp.add_parser("pilot-p3").set_defaults(fn=cmd_pilot_p3)
    sp.add_parser("budget").set_defaults(fn=cmd_budget)
    sp.add_parser("readme").set_defaults(fn=cmd_readme)
    a = ap.parse_args(argv)
    a.fn(a)


if __name__ == "__main__":
    main()
