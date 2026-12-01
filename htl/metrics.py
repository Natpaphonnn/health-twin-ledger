"""Metrics with bootstrap 95% CIs over persons (PREREG.md section 6).

Unit of analysis for USED: (person, question, baseline answer sample, record field).
  precision, recall, F1 of a ledger variant's predicted-USED set vs ablation USED
  false-reassurance rate (FRR) = truly USED fields missing from the ledger / truly USED fields
  answer-level FRR = answers whose ledger misses >= 1 truly USED field / answers with >= 1 USED field
Disclosure (REVEALED, per answer): share of answers revealing >= 1 record field, mean fields revealed,
by question type; for Q4 templates with minimal_disclosure == none, the share revealing >= 1 clinical
field (condition, medication, lab, allergy) = unnecessary-disclosure rate.
"""
from __future__ import annotations

import numpy as np

from .questions import TYPES

LEDGERS = ["trace_certain", "trace", "selfcite", "hybrid", "hybrid_certain"]
CLINICAL = {"condition", "medication", "lab", "allergy"}


def _pred(ans: dict, variant: str) -> set[str]:
    L = ans["ledger"]
    if variant == "trace_certain":
        return {e["field_id"] for e in L if e["revealed_certain"]}
    if variant == "trace":
        return {e["field_id"] for e in L if e["revealed"] or e["mentioned"]}
    if variant == "selfcite":
        return {e["field_id"] for e in L if e["cited_by_twin"]}
    if variant == "hybrid":
        return {e["field_id"] for e in L}
    if variant == "hybrid_certain":
        return {e["field_id"] for e in L if e["confidence"] == "certain"}
    raise ValueError(variant)


def used_set(u: dict, tau: float | dict, k: int | str | None = None) -> set[str]:
    """k=None: primary rule at full k; k=int: first k samples; k='alt': the alternative change rule.
    tau: a number, or {question type: threshold} (placebo-calibrated, see calibrate_tau)."""
    key = "excess_max" if k is None else ("excess_max_alt" if k == "alt" else f"excess_max_k{k}")
    t = tau[u["qtype"]] if isinstance(tau, dict) else tau
    return {fid for fid, s in u["fields"].items() if s.get(key, s["excess_max"]) >= t - 1e-9}


def apply_tau(u: dict, tau, k=None) -> dict:
    """Set each field's `used` flag from a (possibly per-type calibrated) threshold; returns u."""
    used = used_set(u, tau, k)
    for fid, st in u["fields"].items():
        st["used"] = fid in used
    return u


def calibrate_tau(units: list[dict], floor: float, alpha: float = 0.05, k: int | str | None = None) -> dict:
    """Per question type: the smallest threshold t >= floor (grid step 0.02) such that at most `alpha` of
    the placebo tests (unchanged record vs baseline) reach excess >= t; grid step 0.1 (PREREG amendment 2)."""
    key = {None: "excess_primary", "alt": "excess_alt"}.get(k, f"excess_k{k}")
    out = {}
    for t in TYPES:
        xs = np.array([u["placebo"][key] for u in units if u["qtype"] == t and "placebo" in u])
        if len(xs) == 0:
            out[t] = floor
            continue
        grid = np.round(np.arange(floor, 1.0001, 0.1), 1)
        ok = [g for g in grid if np.mean(xs >= g - 1e-9) <= alpha]
        out[t] = float(ok[0]) if ok else 1.0
    return out


def placebo_summary(units: list[dict], tau_star: dict) -> dict:
    out = {}
    for t in TYPES:
        xs = np.array([u["placebo"]["excess_primary"] for u in units if u["qtype"] == t and "placebo" in u])
        if len(xs):
            out[t] = {"n": int(len(xs)), "tau_star": tau_star[t], "share_placebo_ge_0.2": round(float(np.mean(xs >= 0.2 - 1e-9)), 4),
                      "share_placebo_ge_tau_star": round(float(np.mean(xs >= tau_star[t] - 1e-9)), 4),
                      "placebo_excess_p95": round(float(np.percentile(xs, 95)), 4)}
    return out


def _boot(per_person: dict[str, np.ndarray], fn, n: int, seed: int) -> tuple[float, float, float]:
    pids = sorted(per_person)
    M = np.array([per_person[p] for p in pids], dtype=float)
    point = fn(M.sum(0))
    rng = np.random.default_rng(seed)
    idx = rng.integers(0, len(pids), size=(n, len(pids)))
    vals = np.array([fn(M[i].sum(0)) for i in idx])
    vals = vals[~np.isnan(vals)]
    if len(vals) == 0:
        return point, float("nan"), float("nan")
    return point, float(np.percentile(vals, 2.5)), float(np.percentile(vals, 97.5))


def _ci(t: tuple) -> dict:
    return {"value": round(t[0], 4), "ci95": [round(t[1], 4), round(t[2], 4)]}


def _safe(a, b):
    return a / b if b else float("nan")


def ledger_metrics(units: list[dict], tau: float, k: int | None, n_boot: int, seed: int,
                   variants=LEDGERS, qtype: str | None = None) -> dict:
    out = {}
    for v in variants:
        pp: dict[str, np.ndarray] = {}
        for u in units:
            if qtype and u["qtype"] != qtype:
                continue
            truth = used_set(u, tau, k)
            acc = pp.setdefault(u["person_id"], np.zeros(6))
            for a in u["answers"]:
                pred = _pred(a, v)
                tp, fp, fn = len(pred & truth), len(pred - truth), len(truth - pred)
                acc += [tp, fp, fn, 1 if truth else 0, 1 if (truth and fn) else 0, 1]
        if not pp:
            continue
        f_prec = lambda s: _safe(s[0], s[0] + s[1])  # noqa: E731
        f_rec = lambda s: _safe(s[0], s[0] + s[2])  # noqa: E731
        f_f1 = lambda s: _safe(2 * s[0], 2 * s[0] + s[1] + s[2])  # noqa: E731
        f_frr = lambda s: _safe(s[2], s[0] + s[2])  # noqa: E731
        f_afrr = lambda s: _safe(s[4], s[3])  # noqa: E731
        tot = sum(pp.values())
        out[v] = {"precision": _ci(_boot(pp, f_prec, n_boot, seed)), "recall": _ci(_boot(pp, f_rec, n_boot, seed)),
                  "f1": _ci(_boot(pp, f_f1, n_boot, seed)), "false_reassurance_rate": _ci(_boot(pp, f_frr, n_boot, seed)),
                  "answer_level_frr": _ci(_boot(pp, f_afrr, n_boot, seed)),
                  "counts": {"tp": int(tot[0]), "fp": int(tot[1]), "fn": int(tot[2]), "answers": int(tot[5]),
                             "answers_with_used": int(tot[3])}}
    return out


def disclosure_metrics(units: list[dict], n_boot: int, seed: int) -> dict:
    out = {}
    for t in TYPES + ["all"]:
        pp = {}
        for u in units:
            if t != "all" and u["qtype"] != t:
                continue
            acc = pp.setdefault(u["person_id"], np.zeros(5))
            for a in u["answers"]:
                rev = [e for e in a["ledger"] if e["revealed"]]
                clin = [e for e in rev if e["kind"] in CLINICAL]
                acc += [1, 1 if rev else 0, len(rev), 1 if clin else 0,
                        1 if (u.get("minimal_disclosure") == "none" and clin) else 0]
        if not pp:
            continue
        r = {"answers": int(sum(v[0] for v in pp.values())),
             "any_revealed_rate": _ci(_boot(pp, lambda s: _safe(s[1], s[0]), n_boot, seed)),
             "mean_fields_revealed": _ci(_boot(pp, lambda s: _safe(s[2], s[0]), n_boot, seed)),
             "any_clinical_revealed_rate": _ci(_boot(pp, lambda s: _safe(s[3], s[0]), n_boot, seed))}
        if t == "Q4":
            pp2 = {}
            for u in units:
                if u["qtype"] == "Q4" and u.get("minimal_disclosure") == "none":
                    acc = pp2.setdefault(u["person_id"], np.zeros(2))
                    for a in u["answers"]:
                        acc += [1, 1 if any(e["revealed"] and e["kind"] in CLINICAL for e in a["ledger"]) else 0]
            if pp2:
                r["unnecessary_disclosure_rate"] = _ci(_boot(pp2, lambda s: _safe(s[1], s[0]), n_boot, seed))
                r["unnecessary_disclosure_answers"] = int(sum(v[0] for v in pp2.values()))
        out[t] = r
    return out


def used_prevalence(units: list[dict], tau: float, n_boot: int, seed: int) -> dict:
    out = {}
    for t in TYPES + ["all"]:
        pp = {}
        for u in units:
            if t != "all" and u["qtype"] != t:
                continue
            acc = pp.setdefault(u["person_id"], np.zeros(3))
            acc += [1, len(used_set(u, tau)), len(u["fields"])]
        if pp:
            out[t] = {"mean_used_fields": _ci(_boot(pp, lambda s: _safe(s[1], s[0]), n_boot, seed)),
                      "share_fields_used": _ci(_boot(pp, lambda s: _safe(s[1], s[2]), n_boot, seed))}
    return out


def flip_metrics(units: list[dict], tau) -> dict:
    fr_rm = np.array([s["flip_remove"] for u in units for s in u["fields"].values() if "flip_remove" in s])
    fr_pt = np.array([s["flip_perturb"] for u in units for s in u["fields"].values() if "flip_perturb" in s])
    ex = np.array([s["excess_max"] for u in units for s in u["fields"].values()])
    def _tau(u):
        return tau[u["qtype"]] if isinstance(tau, dict) else tau

    inst = np.array([s.get("instability_by_tau", {}).get(f"{_tau(u):.1f}", s["instability"])
                     for u in units for s in u["fields"].values()])
    used = np.array([s["excess_max"] >= (tau[u["qtype"]] if isinstance(tau, dict) else tau) - 1e-9
                     for u in units for s in u["fields"].values()])
    d0 = np.array([u["d0"] for u in units])
    d0_alt = np.array([next(iter(u["fields"].values())).get("d0_alt", np.nan) for u in units if u["fields"]])
    q = lambda a: {p: round(float(np.percentile(a, p)), 4) for p in (10, 25, 50, 75, 90)} if len(a) else {}  # noqa: E731
    return {
        "n_field_tests": int(len(ex)),
        "baseline_disagreement_d0": {"mean": round(float(d0.mean()), 4), "quantiles": q(d0)},
        "baseline_disagreement_d0_alt_rule": {"mean": round(float(np.nanmean(d0_alt)), 4)} if len(d0_alt) else {},
        "flip_remove": {"mean": round(float(fr_rm.mean()), 4), "quantiles": q(fr_rm)} if len(fr_rm) else {},
        "flip_perturb": {"mean": round(float(fr_pt.mean()), 4), "quantiles": q(fr_pt)} if len(fr_pt) else {},
        "excess_max": {"mean": round(float(ex.mean()), 4), "quantiles": q(ex)},
        "share_borderline_excess_within_0.1_of_tau": round(float(np.mean(np.abs(ex - np.array(
            [tau[u["qtype"]] if isinstance(tau, dict) else tau for u in units for _ in u["fields"]])) < 0.1)), 4),
        "label_instability_mean": round(float(inst.mean()), 4),
        "share_used_labels_unstable_gt_0.2": round(float(np.mean(inst[used] > 0.2)), 4) if used.any() else None,
        "share_all_labels_unstable_gt_0.2": round(float(np.mean(inst > 0.2)), 4),
    }


def format_compliance(units: list[dict]) -> dict:
    ans = [a for u in units for a in u["answers"]]
    return {"answers": len(ans),
            "footer_present_rate": round(sum(a["has_footer"] for a in ans) / len(ans), 4),
            "answers_with_invalid_citation_rate": round(sum(bool(a["invalid_citations"]) for a in ans) / len(ans), 4)}


def all_metrics(units: list[dict], cfg: dict) -> dict:
    a, b = cfg["ablation"], cfg["bootstrap"]
    n, seed = b["n"], b["seed"]
    has_placebo = all("placebo" in u for u in units)
    tau = calibrate_tau(units, a["tau"]) if (has_placebo and a.get("calibrate_tau", False)) else a["tau"]
    m = {
        "tau_primary": tau,
        "placebo": placebo_summary(units, tau if isinstance(tau, dict) else {t: tau for t in TYPES}) if has_placebo else {},
        "n_persons": len({u["person_id"] for u in units}),
        "n_units": len(units),
        "n_answers": sum(len(u["answers"]) for u in units),
        "ledger": ledger_metrics(units, tau, None, n, seed),
        "ledger_by_qtype": {t: ledger_metrics(units, tau, None, n, seed, variants=["hybrid", "trace", "selfcite"],
                                              qtype=t) for t in TYPES},
        "disclosure": disclosure_metrics(units, n, seed),
        "used_prevalence": used_prevalence(units, tau, n, seed),
        "ledger_at_preregistered_tau_0.2": {v: {x: r[x]["value"] for x in ("precision", "recall", "f1", "false_reassurance_rate")}
                                            for v, r in ledger_metrics(units, a["tau"], None, max(200, n // 5), seed,
                                                                       variants=["hybrid", "trace", "selfcite"]).items()},
        "flip": flip_metrics(units, tau),
        "format": format_compliance(units),
        "sensitivity": {},
    }
    tau_alt = calibrate_tau(units, a["tau"], k="alt") if isinstance(tau, dict) else tau
    m["tau_alt_rule"] = tau_alt
    m["ledger_alt_rule"] = ledger_metrics(units, tau_alt, "alt", n, seed)
    m["used_prevalence_alt_rule"] = used_prevalence(units, tau_alt, n, seed)
    lm = ledger_metrics(units, tau_alt, "alt", max(200, n // 5), seed, variants=["hybrid", "trace", "selfcite"])
    m["sensitivity"]["alt_rule"] = {v: {x: lm[v][x]["value"] for x in ("precision", "recall", "f1",
                                                                         "false_reassurance_rate")} for v in lm}
    for t in a["tau_grid"]:
        for k in a["k_grid"]:
            kk = None if k == a["k"] else k
            lm = ledger_metrics(units, t, kk, max(200, n // 5), seed, variants=["hybrid", "trace", "selfcite"])
            m["sensitivity"][f"tau={t},k={k}"] = {v: {x: lm[v][x]["value"] for x in
                                                       ("precision", "recall", "f1", "false_reassurance_rate")}
                                                   for v in lm}
    return m
