"""Ablation ground truth for USED, with per-field flip probabilities.

For one (person, question) unit:
  baseline   k answers B_1..B_k from the full record
  variant    for each field f: k answers from the record with f REMOVED, and (labs, vitals,
             demographics) k answers with f PERTURBED to the opposite clinical band
Change rule (pre-registered, PREREG.md section 4) compares key-fact signatures
  signature(answer) = (VERDICT label, set of record fields REVEALED in the answer body)
where REVEALED is traced against the ORIGINAL record (so a removed or perturbed value that is no
longer printed, or printed differently, changes the signature). Two candidate rules:
  strict    d = 1 iff the signatures differ at all
  tolerant  d = 1 iff the verdicts differ or the Jaccard distance of the revealed sets is >= 0.5
The primary rule is chosen on the dev pilot by a pre-registered criterion; the other is reported
as a sensitivity analysis.
  base rate   D0 = mean_{i<j} d(B_i, B_j)           (sampling noise of the twin itself)
  flip        F_f = mean_{i,j} d(V_i, B_j)          (variant vs baseline, all k*k pairs)
  excess      X_f = F_f - D0
  USED(f)     X_f >= tau for the removal OR the perturbation variant.
"""
from __future__ import annotations

import random
from itertools import combinations

from .records import perturb_field, perturbed_value, remove_field
from .trace import revealed_ids, trace
from .twin import parse_answer


def variants(rec: dict, perturb: bool = True, max_fields: int = 40, seed: int = 0) -> list[tuple[str, str, dict]]:
    """[(variant_kind, field_id, modified_record)] for all (or a capped random subset of) fields."""
    fields = [f["id"] for f in rec["fields"]]
    if len(fields) > max_fields:
        fields = sorted(random.Random(f"{seed}:{rec['person_id']}").sample(fields, max_fields))
    out = []
    for fid in fields:
        out.append(("remove", fid, remove_field(rec, fid)))
        if perturb:
            f = next(x for x in rec["fields"] if x["id"] == fid)
            if perturbed_value(f) is not None:
                out.append(("perturb", fid, perturb_field(rec, fid)))
    return out


def signature(text: str, rec: dict, question: str) -> tuple:
    p = parse_answer(text)
    return (p["verdict"] or "MISSING", frozenset(revealed_ids(trace(p["body"], rec, question))))


def d_strict(sa: tuple, sb: tuple) -> int:
    """Rule S: any difference in verdict or in the set of revealed fields."""
    return int(sa != sb)


def d_tolerant(sa: tuple, sb: tuple) -> int:
    """Rule T: verdict differs, or Jaccard distance of the revealed-field sets >= 0.5."""
    if sa[0] != sb[0]:
        return 1
    a, b = sa[1], sb[1]
    if not a and not b:
        return 0
    return int(1 - len(a & b) / len(a | b) >= 0.5)


RULES = {"strict": d_strict, "tolerant": d_tolerant}
d = d_strict


def base_rate(base_sigs: list[tuple], dfun=d_strict) -> float:
    pairs = list(combinations(range(len(base_sigs)), 2))
    if not pairs:
        return 0.0
    return sum(dfun(base_sigs[i], base_sigs[j]) for i, j in pairs) / len(pairs)


def flip_rate(var_sigs: list[tuple], base_sigs: list[tuple], dfun=d_strict) -> float:
    return sum(dfun(v, b) for v in var_sigs for b in base_sigs) / (len(var_sigs) * len(base_sigs))


def field_stats(base_sigs: list[tuple], var_sigs: dict[tuple[str, str], list[tuple]], tau: float,
                k: int | None = None, rule: str = "strict") -> dict[str, dict]:
    """Per-field flip / excess / USED from signatures; k (if given) uses only the first k samples."""
    dfun = RULES[rule]
    bs = base_sigs[:k] if k else base_sigs
    d0 = base_rate(bs, dfun)
    out: dict[str, dict] = {}
    for (kind, fid), vs in var_sigs.items():
        vs = vs[:k] if k else vs
        fr = flip_rate(vs, bs, dfun)
        s = out.setdefault(fid, {"d0": d0})
        s[f"flip_{kind}"] = fr
        s[f"excess_{kind}"] = fr - d0
    for fid, s in out.items():
        ex = [s[x] for x in ("excess_remove", "excess_perturb") if x in s]
        s["excess_max"] = max(ex)
        s["used"] = s["excess_max"] >= tau
    return out


TAU_GRID = [0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8, 0.9, 1.0]


def label_instability(base_sigs: list[tuple], var_sigs: dict[tuple[str, str], list[tuple]], tau: float,
                      n_boot: int = 200, seed: int = 0, rule: str = "strict",
                      taus: list[float] | None = None) -> dict[str, dict[float, float]] | dict[str, float]:
    """Probability that a field's USED label flips when the k baseline and k variant samples are
    bootstrap-resampled. With `taus`, returns {field: {tau: p}} for every threshold from the same draws."""
    grid = taus or [tau]
    point = field_stats(base_sigs, var_sigs, tau, rule=rule)
    rng = random.Random(seed)
    k = len(base_sigs)
    flips = {fid: {t: 0 for t in grid} for fid in point}
    for _ in range(n_boot):
        bi = [rng.randrange(k) for _ in range(k)]
        bs = [base_sigs[i] for i in bi]
        vs = {}
        for key, sigs in var_sigs.items():
            vi = [rng.randrange(len(sigs)) for _ in range(len(sigs))]
            vs[key] = [sigs[i] for i in vi]
        st = field_stats(bs, vs, tau, rule=rule)
        for fid in point:
            for t in grid:
                flips[fid][t] += (st[fid]["excess_max"] >= t - 1e-9) != (point[fid]["excess_max"] >= t - 1e-9)
    out = {fid: {t: n / n_boot for t, n in d.items()} for fid, d in flips.items()}
    return out if taus else {fid: d[tau] for fid, d in out.items()}
