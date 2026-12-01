"""Readable terminal table for one answer's ledger (optionally with the ablation ground truth)."""
from __future__ import annotations

import textwrap


def _cut(s, n):
    s = str(s)
    return s if len(s) <= n else s[: n - 1] + "…"


def ledger_table(ledger: dict, rec: dict, truth: dict | None = None, show_unlisted_used: bool = True) -> str:
    """ledger: output of htl.ledger.build_ledger. truth: unit['fields'] from a run (per-field ablation stats)."""
    rows = []
    hdr = f"{'field':<24} {'value':<30} {'revealed':<10} {'conf':<10} {'cited':<6}"
    if truth is not None:
        hdr += f" {'ablation: flip(rm/pt)':<22} {'USED?':<6}"
    rows.append(hdr)
    rows.append("-" * len(hdr))
    listed = set()
    for e in ledger["entries"]:
        listed.add(e["field_id"])
        rev = "yes" if e["revealed"] else ("mention" if e["mentioned"] else "-")
        line = (f"{_cut(e['field_id'], 24):<24} {_cut(e['value'], 30):<30} {rev:<10} {e['confidence']:<10} "
                f"{'yes' if e['cited_by_twin'] else '-':<6}")
        if truth is not None:
            line += " " + _truth_cols(truth.get(e["field_id"]))
        rows.append(line)
    if truth is not None and show_unlisted_used:
        missed = [fid for fid, s in truth.items() if s["used"] and fid not in listed]
        if missed:
            rows.append("-" * len(hdr))
            rows.append("NOT in ledger but USED by ablation (false reassurance):")
            vals = {f["id"]: f"{f['value']} {f.get('unit') or ''}".strip() for f in rec["fields"]}
            for fid in missed:
                rows.append(f"{_cut(fid, 24):<24} {_cut(vals.get(fid, ''), 30):<30} {'-':<10} {'-':<10} {'-':<6} "
                            + _truth_cols(truth[fid]))
    return "\n".join(rows)


def _truth_cols(s: dict | None) -> str:
    if not s:
        return f"{'n/a':<22} {'n/a':<6}"
    rm = s.get("flip_remove")
    pt = s.get("flip_perturb")
    fl = f"{rm:.2f}" + (f"/{pt:.2f}" if pt is not None else "/ -  ") + f" (base {s['d0']:.2f})"
    return f"{fl:<22} {'YES' if s['used'] else 'no':<6}"


def answer_block(question: str, body: str, verdict: str | None, width: int = 100) -> str:
    wrapped = textwrap.fill(body, width=width, initial_indent="  ", subsequent_indent="  ")
    return f"Q: {question}\nA:\n{wrapped}\n  VERDICT: {verdict}"
