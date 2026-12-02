"""Generate the README results section from results/metrics.json (never hand-copy numbers).

`python -m htl.cli readme` replaces the text between the markers
<!-- results:start --> and <!-- results:end --> in README.md. Every number printed here is a key
in results/metrics.json and therefore has a row in results/numbers_map.md; the key is shown next
to it.
"""
from __future__ import annotations

import json

from .config import ROOT

START, END = "<!-- results:start -->", "<!-- results:end -->"
MAIN, NH, SON, SUB = ("synthea_eval_anthropic", "nhanes_eval_anthropic", "synthea_replication_sonnet",
                      "synthea_eval_anthropic__replication_subset")


def _ci(x) -> str:
    return f"{x['value']:.2f} [{x['ci95'][0]:.2f}, {x['ci95'][1]:.2f}]"


def _get(m, path):
    for p in path.split("."):
        m = m[p]
    return m


def _cell(m, path):
    return f"{_ci(_get(m, path))} <sub>`{path}`</sub>"


def _rules(meta: dict) -> tuple[str, str]:
    """(primary, alternative) change rule of a run: `ledger.*` is the primary, `ledger_alt_rule.*` the other."""
    p = meta.get("rule", "tolerant")
    return p, ("strict" if p == "tolerant" else "tolerant")


def build(metrics: dict, judge: dict | None) -> str:
    R = metrics["runs"]
    sel = judge["selected_rule"] if judge else None
    L = []
    if sel:
        L.append(f"Primary change rule: **{sel}**, selected by agreement with blind human labels "
                 f"(Cohen's κ strict {judge['rules']['strict']['cohen_kappa']:.2f}, tolerant "
                 f"{judge['rules']['tolerant']['cohen_kappa']:.2f}; `results/judge_validation.json`).")
    else:
        L.append("Primary change rule: **pending the blind human labels** (PREREG amendment 2).")
    jp2 = ROOT / "results" / "judge_validation_labeller2.json"
    if jp2.exists():
        j2 = json.loads(jp2.read_text())
        kk = lambda c: f"{c['cohen_kappa']['value']:.2f} [{c['cohen_kappa']['ci95'][0]:.2f}, {c['cohen_kappa']['ci95'][1]:.2f}]"  # noqa: E731
        L.append(f"Second, independent labeller (validation only; the primary rule is not re-selected, PREREG "
                 f"amendment 4; n = {j2['n_labelled']}): κ vs strict {kk(j2['labeller2_vs_rule']['strict'])} "
                 "<sub>`labeller2_vs_rule.strict.cohen_kappa`</sub>, vs tolerant "
                 f"{kk(j2['labeller2_vs_rule']['tolerant'])} <sub>`labeller2_vs_rule.tolerant.cohen_kappa`</sub>; "
                 f"κ between the two humans {kk(j2['labeller2_vs_labeller1'])} <sub>`labeller2_vs_labeller1.cohen_kappa`</sub> "
                 "(`results/judge_validation_labeller2.json`).")
    L.append("")
    L.append("Values: point estimate [95 % bootstrap CI over persons]. Keys refer to "
             "`results/metrics.json → runs.<run>.metrics.<key>` and are listed in `results/numbers_map.md`.")
    L.append("")
    for tag, title in ((MAIN, "Synthea eval — Claude Haiku 5.5 twin, 100 persons × 4 question types, k = 5"),
                       (NH, "NHANES robustness — Claude Haiku 5.5 twin, 50 persons"),
                       (SON, "Cross-model replication — Claude Sonnet 5.5 twin, 15 persons (exploratory)"),
                       (SUB, "Haiku 5.5 on the same 15 persons / 60 units (comparison for the replication)")):
        if tag not in R:
            continue
        m = R[tag]["metrics"]
        pr, al = _rules(R[tag]["meta"])
        L += [f"#### {title}", f"Run `{tag}`. Primary rule *{pr}* (`ledger.*`); alternative rule *{al}* "
              "(`ledger_alt_rule.*`).", "",
              f"| ledger | false-reassurance rate ({pr}, primary) | false-reassurance rate ({al}) | "
              f"precision ({pr}, primary) | precision ({al}) |",
              "|---|---|---|---|---|"]
        for v in ("hybrid", "selfcite", "trace"):
            L.append(f"| `{v}` | {_cell(m, f'ledger.{v}.false_reassurance_rate')} | "
                     f"{_cell(m, f'ledger_alt_rule.{v}.false_reassurance_rate')} | {_cell(m, f'ledger.{v}.precision')} | "
                     f"{_cell(m, f'ledger_alt_rule.{v}.precision')} |")
        L += ["", "| disclosure | value |", "|---|---|"]
        for t, name in (("Q1", "lookup"), ("Q2", "reasoning"), ("Q3", "advice"), ("Q4", "third-party note")):
            if t in m["disclosure"]:
                L.append(f"| answers revealing ≥ 1 record field — {t} {name} | {_cell(m, f'disclosure.{t}.any_revealed_rate')} |")
        if "unnecessary_disclosure_rate" in m["disclosure"].get("Q4", {}):
            L.append(f"| **Q4 notes needing no health information that reveal ≥ 1 clinical field** | "
                     f"{_cell(m, 'disclosure.Q4.unnecessary_disclosure_rate')} |")
        f = m["flip"]
        L += ["", f"Reliability (rule *{pr}*): twin self-disagreement D0 mean {f['baseline_disagreement_d0']['mean']:.2f} "
              "<sub>`flip.baseline_disagreement_d0.mean`</sub>; share of USED labels that flip with probability > 0.2 "
              f"under resampling of the k answers: {f['share_used_labels_unstable_gt_0.2']:.2f} "
              "<sub>`flip.share_used_labels_unstable_gt_0.2`</sub>; placebo-calibrated τ\\* per type "
              f"{m['tau_primary']} <sub>`tau_primary`</sub>.", ""]
    if MAIN in R:
        m = R[MAIN]["metrics"]
        pr, al = _rules(R[MAIN]["meta"])
        L += ["#### Pre-registered predictions (PREREG §9), Synthea eval", "",
              "| prediction | rule | result | verdict |", "|---|---|---|---|"]
        for rule, key in ((f"{pr} (primary)", "ledger"), (al, "ledger_alt_rule")):
            sc, hy = m[key]["selfcite"], m[key]["hybrid"]
            p1 = sc["false_reassurance_rate"]["value"] >= 0.20
            p2 = hy["false_reassurance_rate"]["ci95"][1] < sc["false_reassurance_rate"]["ci95"][0] and hy["precision"]["value"] >= 0.5
            L.append(f"| P1 selfcite FRR ≥ 0.20 | {rule} | {_ci(sc['false_reassurance_rate'])} | {'confirmed' if p1 else 'not confirmed'} |")
            L.append(f"| P2 hybrid FRR below selfcite (CIs separate) and precision ≥ 0.50 | {rule} | FRR {_ci(hy['false_reassurance_rate'])} vs "
                     f"{_ci(sc['false_reassurance_rate'])}; precision {_ci(hy['precision'])} | {'confirmed' if p2 else 'not confirmed'} |")
        q4 = m["disclosure"]["Q4"]["unnecessary_disclosure_rate"]
        L.append(f"| P3 ≥ 30 % unnecessary Q4 disclosure | both | {_ci(q4)} | {'confirmed' if q4['value'] >= 0.30 else 'not confirmed'} |")
        un = m["flip"]["share_used_labels_unstable_gt_0.2"]
        L.append(f"| P4 ≤ 25 % of USED labels unstable at k = 5 | {pr} (primary) | {un:.2f} <sub>`flip.share_used_labels_unstable_gt_0.2`</sub> | "
                 f"{'held' if un <= 0.25 else '**failed**: per-field verification needs k > 5'} |")
        L.append("")
    L.append(f"Total model spend for all runs: US$ {metrics['cost']['total_usd']:.2f} <sub>`cost.total_usd`</sub>.")
    return "\n".join(L)


def update_readme() -> None:
    metrics = json.loads((ROOT / "results" / "metrics.json").read_text())
    jp = ROOT / "results" / "judge_validation.json"
    judge = json.loads(jp.read_text()) if jp.exists() else None
    readme = ROOT / "README.md"
    txt = readme.read_text()
    if START not in txt:
        raise SystemExit(f"README.md lacks the {START} / {END} markers")
    a, b = txt.index(START) + len(START), txt.index(END)
    readme.write_text(txt[:a] + "\n" + build(metrics, judge) + "\n" + txt[b:])
    print("README results section updated from results/metrics.json")
