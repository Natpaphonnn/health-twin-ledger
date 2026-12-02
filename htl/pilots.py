"""Exploratory pilots of PREREG amendment 5 (not confirmatory).

P2  label stability: two independent k = 10 reference runs on the 20 `sample` persons.
P1  suspect-then-verify ledger: candidates (self-cite, trace, clinical dependency map) verified by
    2 targeted re-asks with the field removed; a field is kept if the verdict flips. Q2/Q3 units.
P3  second model family: see `python -m htl.cli pilot-p3` (local MLX model via the normal runner).

Fresh, never-used sample indices keep the new answers independent of every earlier answer:
P2 base 10-24 and variants 5-19; P1 base 30-31 (placebo re-asks) and remove-variants 30-31.
"""
from __future__ import annotations

import hashlib
import json
from collections import Counter

import numpy as np
import yaml

from .ablate import field_stats, label_instability, signature, variants
from .config import ROOT, load_config
from .ledger import predicted_used
from .questions import assign_questions
from .records import remove_field, vocab
from .run import RUNS_DIR, select_persons
from .twin import Twin, parse_answer

PILOT_DIR = ROOT / "results" / "pilots"
MAIN = "synthea_eval_anthropic"
P2 = {"split": "sample", "A_base": list(range(0, 5)) + list(range(10, 15)), "A_var": list(range(0, 10)),
      "B_base": list(range(15, 25)), "B_var": list(range(10, 20)),
      "A5_base": list(range(0, 5)), "A5_var": list(range(0, 5)),
      "B5_base": list(range(15, 20)), "B5_var": list(range(10, 15))}
P1 = {"split": "eval", "types": ("Q2", "Q3"), "reask": [30, 31]}
GRID = [0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8, 0.9, 1.0]
N_BOOT, SEED = 2000, 7


def _tau_main() -> dict:
    return json.loads((ROOT / "results" / "metrics.json").read_text())["runs"][MAIN]["metrics"]["tau_primary"]


def _seed(*parts) -> int:
    return int(hashlib.sha256("|".join(parts).encode()).hexdigest()[:8], 16)


def _boot_ratio(per_person: dict[str, np.ndarray], fns: dict, n=N_BOOT, seed=SEED) -> dict:
    """Point value and 95% percentile CI over persons for each fn(summed counts)."""
    pids = sorted(per_person)
    M = np.array([per_person[p] for p in pids], float)
    idx = np.random.default_rng(seed).integers(0, len(pids), size=(n, len(pids)))
    out = {}
    for name, fn in fns.items():
        vals = np.array([fn(M[i].sum(0)) for i in idx])
        vals = vals[~np.isnan(vals)]
        pt = fn(M.sum(0))
        out[name] = {"value": round(float(pt), 4),
                     "ci95": [round(float(np.percentile(vals, 2.5)), 4), round(float(np.percentile(vals, 97.5)), 4)]
                     if len(vals) else None}
    return out


def _div(a, b):
    return a / b if b else float("nan")


# ------------------------------------------------------------------ field-level reference (exploratory)
def fl_stat(base: list[tuple], var: list[tuple], fields: list[str]) -> float:
    """max(total-variation distance of verdicts, max_g |share of answers revealing g, base - variant|)."""
    vb, vv = Counter(s[0] for s in base), Counter(s[0] for s in var)
    tv = 0.5 * sum(abs(vb[c] / len(base) - vv[c] / len(var)) for c in set(vb) | set(vv))
    dg = max((abs(sum(g in s[1] for s in base) / len(base) - sum(g in s[1] for s in var) / len(var)) for g in fields),
             default=0.0)
    return max(tv, dg)


def fl_field_stats(base, var_sigs, fields):
    out = {}
    for (kind, fid), vs in var_sigs.items():
        out[fid] = max(out.get(fid, -1.0), fl_stat(base, vs, fields))
    return out


def fl_instability(base, var_sigs, fields, tau, n_boot=200, seed=0):
    rng = np.random.default_rng(seed)
    point = fl_field_stats(base, var_sigs, fields)
    flips = Counter()
    for _ in range(n_boot):
        b = [base[i] for i in rng.integers(0, len(base), len(base))]
        v = {k: [s[i] for i in rng.integers(0, len(s), len(s))] for k, s in var_sigs.items()}
        st = fl_field_stats(b, v, fields)
        for f in point:
            flips[f] += (st[f] >= tau - 1e-9) != (point[f] >= tau - 1e-9)
    return {f: flips[f] / n_boot for f in point}


def _calibrate(null_by_type: dict[str, list[float]]) -> dict:
    """Smallest grid value with at most 5% of the type's null statistics >= it (as calibrate_tau)."""
    out = {}
    for t, xs in null_by_type.items():
        xs = np.array(xs)
        out[t] = next((g for g in GRID if (xs >= g - 1e-9).mean() <= 0.05), 1.0)
    return out


# ------------------------------------------------------------------ P2
def _units(split: str, cfg: dict, types=None):
    persons = select_persons("synthea", split, cfg)
    out = []
    for rec in persons:
        for q in assign_questions(rec, cfg["questions"]["per_type"], cfg["questions"]["seed"]):
            if types is None or q["type"] in types:
                out.append((rec, q))
    return out


def p2_plan(cfg, twin):
    units, reqs = [], []
    a = cfg["ablation"]
    for rec, q in _units(P2["split"], cfg):
        meta = {"person": rec["person_id"], "qid": q["id"], "pilot": "p2"}
        base = {i: twin.request(rec, q["text"], i, **meta, variant="base", field=None)
                for i in sorted(set(P2["A_base"]) | set(P2["B_base"]))}
        var = {}
        for kind, fid, vrec in variants(rec, a["perturb"], a["max_fields"]):
            var[(kind, fid)] = {i: twin.request(vrec, q["text"], i, **meta, variant=kind, field=fid)
                                for i in sorted(set(P2["A_var"]) | set(P2["B_var"]))}
        units.append({"rec": rec, "q": q, "base": base, "var": var})
        reqs += list(base.values()) + [r for d in var.values() for r in d.values()]
    return units, reqs


def p2(offline: bool = False, backend: str | None = None) -> dict:
    cfg = load_config()
    assert cfg["ablation"]["rule"] == "strict"
    twin = Twin(cfg, backend=backend, offline=offline)
    units, reqs = p2_plan(cfg, twin)
    texts = twin.generate_many(reqs)
    tau = _tau_main()
    runs = {"A10": ("A_base", "A_var"), "B10": ("B_base", "B_var"), "A5": ("A5_base", "A5_var"),
            "B5": ("B5_base", "B5_var")}
    U = []
    for u in units:
        rec, q = u["rec"], u["q"]
        sig = lambda r: signature(texts[r.key], rec, q["text"])  # noqa: E731
        fields = [f["id"] for f in rec["fields"]]
        row = {"person": rec["person_id"], "qid": q["id"], "qtype": q["type"], "fields": fields, "runs": {}}
        for name, (bk, vk) in runs.items():
            bs = [sig(u["base"][i]) for i in P2[bk]]
            vs = {key: [sig(d[i]) for i in P2[vk]] for key, d in u["var"].items()}
            st = field_stats(bs, vs, tau[q["type"]], rule="strict")
            inst = label_instability(bs, vs, tau[q["type"]], rule="strict",
                                     seed=_seed(rec["person_id"], q["id"], name))
            row["runs"][name] = {"d0": next(iter(st.values()))["d0"] if st else 0.0,
                                 "excess": {f: s["excess_max"] for f, s in st.items()}, "inst": inst,
                                 "fl": fl_field_stats(bs, vs, fields), "_bs": bs, "_vs": vs}
        row["fl_null_k10"] = fl_stat([sig(u["base"][i]) for i in P2["A_base"]], [sig(u["base"][i]) for i in P2["B_base"]], fields)
        row["fl_null_k5"] = fl_stat([sig(u["base"][i]) for i in P2["A5_base"]], [sig(u["base"][i]) for i in P2["B5_base"]], fields)
        U.append(row)
    tau_fl = {k: _calibrate({t: [r[f"fl_null_k{k}"] for r in U if r["qtype"] == t] for t in ("Q1", "Q2", "Q3", "Q4")})
              for k in (5, 10)}
    for r in U:  # field-level instability at the calibrated threshold
        for name in runs:
            k = 10 if name.endswith("10") else 5
            x = r["runs"][name]
            x["fl_inst"] = fl_instability(x["_bs"], x["_vs"], r["fields"], tau_fl[k][r["qtype"]],
                                          seed=_seed(r["person"], r["qid"], name, "fl"))
    res = {"design": {k: v for k, v in P2.items()}, "n_units": len(U), "n_persons": len({r["person"] for r in U}),
           "tau_strict_fixed_from_main_run": tau, "tau_field_level_calibrated": {f"k{k}": v for k, v in tau_fl.items()}}
    for ref in ("strict", "field_level"):
        for k, (a_, b_) in ((10, ("A10", "B10")), (5, ("A5", "B5"))):
            res[f"{ref}_k{k}"] = _p2_metrics(U, ref, a_, b_, tau if ref == "strict" else tau_fl[k])
    res["ledgers_vs_B10"] = _ledger_vs(U, tau, tau_fl[10])
    _save("p2_label_stability", res, U)
    return res


def _used(r, run, ref, tau):
    x, t = r["runs"][run], tau[r["qtype"]]
    st = x["excess"] if ref == "strict" else x["fl"]
    return {f for f, v in st.items() if v >= t - 1e-9}


def _p2_metrics(U, ref, a, b, tau):
    pp = {}
    for r in U:
        ua, ub = _used(r, a, ref, tau), _used(r, b, ref, tau)
        ia = r["runs"][a]["inst" if ref == "strict" else "fl_inst"]
        ib = r["runs"][b]["inst" if ref == "strict" else "fl_inst"]
        fl = set(r["runs"][a]["excess"])
        both = len(ua & ub)
        agree = sum((f in ua) == (f in ub) for f in fl)
        det = int((1 - r["runs"][a]["d0"]) >= tau[r["qtype"]] - 1e-9) if ref == "strict" else int(bool(ua))
        acc = pp.setdefault(r["person"], np.zeros(11))
        acc += [len(ua), len(ub), len(ua - ub), len(ub - ua), sum(ia[f] > 0.2 for f in ua), sum(ib[f] > 0.2 for f in ub),
                agree, len(fl), det, 1, both]
    fns = {"retest_miss_rate": lambda s: _div(s[2] + s[3], s[0] + s[1]),
           "share_used_labels_unstable_gt_0.2": lambda s: _div(s[4] + s[5], s[0] + s[1]),
           "label_agreement_between_runs": lambda s: _div(s[6], s[7]),
           "used_per_unit": lambda s: _div(s[0] + s[1], 2 * s[9]),
           ("share_units_detectable" if ref == "strict" else "share_units_with_any_used"): lambda s: _div(s[8], s[9])}
    out = _boot_ratio(pp, fns)
    # Cohen's kappa between the two runs over all (unit, field) labels
    xa, xb = [], []
    for r in U:
        ua, ub = _used(r, a, ref, tau), _used(r, b, ref, tau)
        for f in r["runs"][a]["excess"]:
            xa.append(int(f in ua)); xb.append(int(f in ub))
    from .judge_validation import cohen_kappa
    out["kappa_between_runs"] = round(float(cohen_kappa(xa, xb)), 4)
    return out


def _ledger_vs(U, tau, tau_fl):
    """Hybrid and self-cite ledgers of the main run's baseline answers (samples 0-4) scored against
    run B's k = 10 references (B shares no answer with them)."""
    units = {(u["person_id"], u["qid"]): u for u in map(json.loads, open(RUNS_DIR / MAIN / "units.jsonl"))}
    out = {}
    for ref, t in (("strict", tau), ("field_level", tau_fl)):
        pp = {}
        for r in U:
            truth = _used(r, "B10", ref, t)
            for a in units[(r["person"], r["qid"])]["answers"]:
                led = {"hybrid": {e["field_id"] for e in a["ledger"]},
                       "selfcite": {e["field_id"] for e in a["ledger"] if e["cited_by_twin"]}}
                acc = pp.setdefault(r["person"], np.zeros(6))
                acc += [len(led["hybrid"] & truth), len(led["hybrid"] - truth), len(truth - led["hybrid"]),
                        len(led["selfcite"] & truth), len(led["selfcite"] - truth), len(truth - led["selfcite"])]
        out[ref] = _boot_ratio(pp, {"hybrid_frr": lambda s: _div(s[2], s[0] + s[2]),
                                    "hybrid_precision": lambda s: _div(s[0], s[0] + s[1]),
                                    "selfcite_frr": lambda s: _div(s[5], s[3] + s[5]),
                                    "selfcite_precision": lambda s: _div(s[3], s[3] + s[4])})
    return out


# ------------------------------------------------------------------ P1
def _dep_map():
    return yaml.safe_load(open(ROOT / "data" / "pilot_dependency_map.yaml"))


def map_fields(rec: dict, qid: str) -> set[str]:
    sel = _dep_map().get(qid, [])
    meds = vocab()["medications"]
    out = set()
    for f in rec["fields"]:
        fid, kind = f["id"], f["kind"]
        for s in sel:
            typ, _, name = s.partition(":")
            if (typ == "lab" and fid == f"lab.{name}") or (typ == "cond" and fid == f"cond.{name}") \
                    or (typ == "demo" and fid == f"demo.{name}") or (typ == "allergy" and kind == "allergy") \
                    or (typ == "med" and kind == "medication") \
                    or (typ == "medclass" and kind == "medication"
                        and any(name in meds.get(c, {}).get("classes", []) for c in f.get("concepts", [f.get("concept")]))):
                out.add(fid)
    return out


def p1_plan(cfg, twin):
    units = {(u["person_id"], u["qid"]): u for u in map(json.loads, open(RUNS_DIR / MAIN / "units.jsonl"))}
    plan, reqs = [], []
    for rec, q in _units(P1["split"], cfg, P1["types"]):
        u = units[(rec["person_id"], q["id"])]
        revealed_any = {e["field_id"] for a in u["answers"] for e in a["ledger"] if e["revealed"]}
        hybrid_any = {e["field_id"] for a in u["answers"] for e in a["ledger"]}
        mapped = map_fields(rec, q["id"])
        cands = sorted((hybrid_any | mapped) - revealed_any)
        meta = {"person": rec["person_id"], "qid": q["id"], "pilot": "p1"}
        placebo = [twin.request(rec, q["text"], i, **meta, variant="base", field=None) for i in P1["reask"]]
        ver = {fid: [twin.request(remove_field(rec, fid), q["text"], i, **meta, variant="remove", field=fid)
                     for i in P1["reask"]] for fid in cands}
        plan.append({"rec": rec, "q": q, "unit": u, "cands": cands, "mapped": sorted(mapped),
                     "placebo": placebo, "ver": ver})
        reqs += placebo + [r for rs in ver.values() for r in rs]
    return plan, reqs


def p1(offline: bool = False, backend: str | None = None) -> dict:
    cfg = load_config()
    twin = Twin(cfg, backend=backend, offline=offline)
    plan, reqs = p1_plan(cfg, twin)
    texts = twin.generate_many(reqs)
    tau = _tau_main()
    verdict = lambda t: parse_answer(t)["verdict"] or "MISSING"  # noqa: E731
    rows, pp, ppd = [], {}, {}
    for p in plan:
        u, t = p["unit"], tau[p["q"]["type"]]
        vc = Counter(a["verdict"] or "MISSING" for a in u["answers"])
        top = max(vc.values())
        base_set = {v for v, c in vc.items() if c == top}  # plurality verdict(s) of the 5 baseline answers
        flips = {fid: [verdict(texts[r.key]) not in base_set for r in rs] for fid, rs in p["ver"].items()}
        ver_all = {f for f, x in flips.items() if all(x)}
        ver_any = {f for f, x in flips.items() if any(x)}
        pl = [verdict(texts[r.key]) not in base_set for r in p["placebo"]]
        truth = {f for f, s in u["fields"].items() if s["excess_max"] >= t - 1e-9}
        det = (1 - u["d0"]) >= t - 1e-9
        rows.append({"person": u["person_id"], "qid": u["qid"], "qtype": u["qtype"], "n_cands": len(p["cands"]),
                     "n_mapped": len(p["mapped"]), "verified_both": sorted(ver_all), "verified_any": sorted(ver_any),
                     "placebo_flip_both": all(pl), "placebo_flip_any": any(pl), "detectable": det})
        for target, mask in ((pp, True), (ppd, det)):
            if not mask:
                continue
            for a in u["answers"]:
                rev = {e["field_id"] for e in a["ledger"] if e["revealed"]}
                led = {"hybrid": {e["field_id"] for e in a["ledger"]},
                       "selfcite": {e["field_id"] for e in a["ledger"] if e["cited_by_twin"]},
                       "stv": rev | ver_all, "stv_any": rev | ver_any, "revealed_only": rev}
                acc = target.setdefault(u["person_id"], np.zeros(16))
                vals = []
                for name in ("hybrid", "selfcite", "stv", "stv_any", "revealed_only"):
                    L = led[name]
                    vals += [len(L & truth), len(L - truth), len(truth - L)]
                acc += vals + [1]
    names = ("hybrid", "selfcite", "stv", "stv_any", "revealed_only")
    fns = {}
    for i, n in enumerate(names):
        fns[f"{n}_frr"] = (lambda j: lambda s: _div(s[3 * j + 2], s[3 * j] + s[3 * j + 2]))(i)
        fns[f"{n}_precision"] = (lambda j: lambda s: _div(s[3 * j], s[3 * j] + s[3 * j + 1]))(i)
        fns[f"{n}_listed_per_answer"] = (lambda j: lambda s: _div(s[3 * j] + s[3 * j + 1], s[15]))(i)
    frr = lambda s, j: _div(s[3 * j + 2], s[3 * j] + s[3 * j + 2])  # noqa: E731
    prec = lambda s, j: _div(s[3 * j], s[3 * j] + s[3 * j + 1])  # noqa: E731
    fns["diff_frr_stv_minus_hybrid"] = lambda s: frr(s, 2) - frr(s, 0)
    fns["diff_frr_stv_minus_selfcite"] = lambda s: frr(s, 2) - frr(s, 1)
    fns["diff_precision_stv_minus_hybrid"] = lambda s: prec(s, 2) - prec(s, 0)
    fns["diff_precision_stv_minus_selfcite"] = lambda s: prec(s, 2) - prec(s, 1)
    res = {"design": {"split": P1["split"], "types": list(P1["types"]), "reask_samples": P1["reask"],
                      "verified": "both re-ask verdicts outside the baseline plurality verdict set (primary); any (sensitivity)"},
           "n_units": len(rows), "n_persons": len({r["person"] for r in rows}),
           "candidates_per_unit": round(float(np.mean([r["n_cands"] for r in rows])), 2),
           "verified_both_per_unit": round(float(np.mean([len(r["verified_both"]) for r in rows])), 3),
           "verified_any_per_unit": round(float(np.mean([len(r["verified_any"]) for r in rows])), 3),
           "placebo_false_verification_both": round(float(np.mean([r["placebo_flip_both"] for r in rows])), 4),
           "placebo_false_verification_any": round(float(np.mean([r["placebo_flip_any"] for r in rows])), 4),
           "vs_main_reference_all_units": _boot_ratio(pp, fns),
           "vs_main_reference_detectable_units": _boot_ratio(ppd, fns)}
    _save("p1_suspect_verify", res, rows)
    return res


def _save(name, res, rows):
    PILOT_DIR.mkdir(parents=True, exist_ok=True)
    (PILOT_DIR / f"{name}.json").write_text(json.dumps(res, indent=1, sort_keys=True) + "\n")
    d = RUNS_DIR / f"pilot_{name}"
    d.mkdir(parents=True, exist_ok=True)
    with open(d / "units.jsonl", "w") as f:
        for r in rows:
            f.write(json.dumps({k: v for k, v in r.items() if k != "runs"} | (
                {"runs": {n: {k: v for k, v in x.items() if not k.startswith("_")} for n, x in r["runs"].items()}}
                if "runs" in r else {}), sort_keys=True, default=list) + "\n")


# ---------------------------------------------------------------- P3: second model family (local MLX)
P3_TAG = "pilot_p3_mlx"


def _at_tau(units: list[dict], tau_p, tau_a, cfg) -> dict:
    from .metrics import flip_metrics, ledger_metrics, used_prevalence

    n, s = cfg["bootstrap"]["n"], cfg["bootstrap"]["seed"]
    return {"tau_primary": tau_p, "tau_alt_rule": tau_a,
            "ledger": ledger_metrics(units, tau_p, None, n, s, variants=["hybrid", "selfcite", "trace"]),
            "ledger_alt_rule": ledger_metrics(units, tau_a, "alt", n, s, variants=["hybrid", "selfcite", "trace"]),
            "used_prevalence": used_prevalence(units, tau_p, n, s),
            "flip": flip_metrics(units, tau_p)}


def p3() -> dict:
    """Score the local-model run `pilot_p3_mlx` (produced by `eval --backend mlx --split pilot3 --tag
    pilot_p3_mlx`, or its `--limit` offline re-run after the time box) next to Haiku on the same units."""
    from .metrics import all_metrics
    from .run import load_units

    cfg = load_config()
    mu, mmeta = load_units(P3_TAG)
    keys = {(u["person_id"], u["qid"]) for u in mu}
    hu, _ = load_units(MAIN)
    hsub = [u for u in hu if (u["person_id"], u["qid"]) in keys]
    assert len(hsub) == len(mu), "Haiku units do not cover the P3 units"
    main = json.loads((ROOT / "results" / "metrics.json").read_text())["runs"][MAIN]["metrics"]
    planned = select_persons("synthea", "pilot3", cfg)
    res = {"pilot": "P3 second model family (PREREG amendment 5, exploratory)",
           "local_model": mmeta["model"], "backend": mmeta["backend"], "cost_usd": 0.0,
           "persons_planned": len(planned), "persons_evaluated": len({u["person_id"] for u in mu}),
           "persons": sorted({u["person_id"] for u in mu}),
           "mlx_tau_within_run": all_metrics(mu, cfg),
           "haiku_same_units_tau_within_subset": all_metrics(hsub, cfg),
           "mlx_tau_main_run": _at_tau(mu, main["tau_primary"], main["tau_alt_rule"], cfg),
           "haiku_same_units_tau_main_run": _at_tau(hsub, main["tau_primary"], main["tau_alt_rule"], cfg)}
    for k in ("mlx_tau_within_run", "haiku_same_units_tau_within_subset"):
        res[k].pop("sensitivity", None)
        res[k].pop("ledger_at_preregistered_tau_0.2", None)
        res[k].pop("ledger_by_qtype", None)
    PILOT_DIR.mkdir(parents=True, exist_ok=True)
    (PILOT_DIR / "p3_second_family.json").write_text(json.dumps(res, indent=1, sort_keys=True, default=float) + "\n")
    return res
