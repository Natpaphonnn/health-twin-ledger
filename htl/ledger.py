"""Per-answer disclosure ledger.

For one answer the ledger lists every record field predicted USED and/or REVEALED, each with a
confidence label. It is computed from the answer text and the person's own record only (no model
calls), so the person can re-derive it independently; the ablation ground truth (ablate.py) is the
expensive, re-runnable check.

Sources of evidence
  trace      value / name found in the answer (REVEALED) or the measurement/class named (MENTIONED)
  selfcite   the twin's own SOURCES line (tags it says it relied on)
Ledger variants evaluated (PREREG.md section 5)
  trace_certain  REVEALED-certain fields only
  trace          all REVEALED + MENTIONED fields
  selfcite       fields cited in SOURCES
  hybrid         trace U selfcite   (the product ledger)
Confidence (hybrid): certain = REVEALED-certain, or REVEALED-uncertain and also self-cited;
everything else uncertain.
"""
from __future__ import annotations

from .records import field_by_id
from .trace import trace
from .twin import parse_answer

VARIANTS = ["trace_certain", "trace", "selfcite", "hybrid"]


def build_ledger(answer_text: str, rec: dict, question: str) -> dict:
    p = parse_answer(answer_text)
    ev = trace(p["body"], rec, question)
    ids = {f["id"] for f in rec["fields"]}
    cited = {s for s in p["sources"] if s in ids}
    invalid = sorted(set(p["sources"]) - ids)
    entries = []
    for fid in [f["id"] for f in rec["fields"]]:
        e = ev.get(fid)
        in_trace = e is not None
        if not in_trace and fid not in cited:
            continue
        revealed = bool(e and e.revealed)
        certain = bool(e and e.revealed and (e.certain or fid in cited))
        f = field_by_id(rec, fid)
        entries.append({
            "field_id": fid,
            "kind": f["kind"],
            "value": f["value"] if f["kind"] != "lab" else f"{f['value']} {f.get('unit', '')}".strip(),
            "date": f.get("date"),
            "revealed": revealed,
            "revealed_certain": bool(e and e.revealed and e.certain),
            "mentioned": bool(e and e.mentioned and not e.revealed),
            "cited_by_twin": fid in cited,
            "used_pred": True,
            "confidence": "certain" if certain else "uncertain",
            "evidence": e.snippets if e else [],
        })
    return {"verdict": p["verdict"], "has_footer": p["has_footer"], "invalid_citations": invalid,
            "entries": entries, "body": p["body"]}


def predicted_used(ledger: dict, variant: str) -> set[str]:
    es = ledger["entries"]
    if variant == "trace_certain":
        return {e["field_id"] for e in es if e["revealed_certain"]}
    if variant == "trace":
        return {e["field_id"] for e in es if e["revealed"] or e["mentioned"]}
    if variant == "selfcite":
        return {e["field_id"] for e in es if e["cited_by_twin"]}
    if variant == "hybrid":
        return {e["field_id"] for e in es}
    if variant == "hybrid_certain":
        return {e["field_id"] for e in es if e["confidence"] == "certain"}
    raise ValueError(variant)


def revealed_set(ledger: dict) -> set[str]:
    return {e["field_id"] for e in ledger["entries"] if e["revealed"]}
