"""Trace an answer back to record fields (REVEALED / MENTIONED), with confidence labels.

Pre-registered matching rules (PREREG.md section 3):
  Labs/vitals  a number x in the answer matches value v if x equals v rounded to x's displayed
               precision (e.g. v=7.94 matches "7.9" and "8"). Blood pressure matches "S/D" with
               |dS|,|dD| <= 1. A value match is REVEALED-certain if a name for the measurement
               appears within the proximity window; otherwise REVEALED-uncertain if the number is
               distinctive (has decimals or is >= 10), else ignored.
  Dates        a field date matches an exact ISO date, or month+year written out / numeric
               (e.g. "March 2021", "2021-03", "03/2021"). A date with a dated field's name nearby is
               REVEALED for that field only (certain for an exact day, uncertain for month-only); a
               date with no such name nearby is MENTIONED for every field carrying it (amendment 1).
  Names        conditions, medications (ingredients, brand names), allergens: case-insensitive
               whole-word match of the record name or a vocabulary synonym -> REVEALED-certain,
               downgraded to uncertain when the same words already appear in the question.
  Demographics explicit age band / decade / age in band -> REVEALED-certain; sex words -> uncertain.
  Concept only a measurement/drug-class/allergy word without the value -> MENTIONED (uncertain).
"""
from __future__ import annotations

import functools
import re
from dataclasses import dataclass, field

from .records import vocab

PROX_BEFORE, PROX_AFTER = 70, 40

MONTHS = ["january", "february", "march", "april", "may", "june", "july", "august", "september",
          "october", "november", "december"]
MED_STOPWORDS = {"oral", "tablet", "tablets", "extended", "release", "hydrochloride", "sodium", "injectable",
                 "suspension", "metered", "dose", "inhaler", "capsule", "solution", "chewable", "transdermal",
                 "system", "actuat", "pack", "topical", "cream", "mucosal", "spray", "injector", "powder",
                 "potassium", "bitartrate", "maleate", "acetate", "sulfate", "human", "regular", "isophane",
                 "nasal", "abuse", "deterrent", "delayed", "film", "coated", "disintegrating", "prefilled",
                 "syringe", "hyclate", "phosphate", "calcium", "magnesium", "citrate", "succinate", "tartrate",
                 "besylate", "propionate", "vitamin", "acid", "drug", "implant", "patch", "auto"}


@dataclass
class Evidence:
    field_id: str
    revealed: bool = False
    mentioned: bool = False
    certain: bool = False
    date_revealed: bool = False
    snippets: list[str] = field(default_factory=list)

    @property
    def confidence(self) -> str:
        return "certain" if self.certain else "uncertain"

    def add(self, *, revealed: bool, certain: bool, snippet: str) -> None:
        self.revealed |= revealed
        self.mentioned |= not revealed
        self.certain |= certain and revealed
        if snippet and snippet not in self.snippets and len(self.snippets) < 4:
            self.snippets.append(snippet)


# ------------------------------------------------------------------ helpers

def _wre(words) -> re.Pattern | None:
    words = sorted({w.lower() for w in words if w}, key=len, reverse=True)
    if not words:
        return None
    return re.compile(r"(?<![A-Za-z0-9])(" + "|".join(re.escape(w) for w in words) + r")(?![A-Za-z0-9])", re.I)


def _snip(text: str, a: int, b: int) -> str:
    return text[max(0, a - 25): min(len(text), b + 25)].replace("\n", " ").strip()


_NUM = re.compile(r"(?<![\d.\-/])(\d{1,4}(?:\.\d+)?)(?![\d/]|\.\d)")
_BP = re.compile(r"(?<!\d)(\d{2,3})\s*/\s*(\d{2,3})(?!\d)")
_ISO = re.compile(r"\b(\d{4})-(\d{2})(?:-(\d{2}))?\b")
_MY = re.compile(r"\b(" + "|".join(MONTHS) + r"|" + "|".join(m[:3] for m in MONTHS) + r")\.?\s+(\d{4})\b", re.I)
_NUMMY = re.compile(r"\b(\d{1,2})/(\d{4})\b")


def _numbers(text: str):
    for m in _NUM.finditer(text):
        s = m.group(1)
        nd = len(s.split(".")[1]) if "." in s else 0
        yield float(s), nd, m.start(), m.end()


def value_matches(x: float, nd: int, v: float) -> bool:
    """x equals v rounded to x's displayed precision."""
    return abs(round(v, nd) - x) < 1e-6


@functools.lru_cache(maxsize=None)
def _lab_alias_re(concept: str) -> re.Pattern:
    v = vocab()
    words = list(v["labs"][concept]["aliases"])
    for g in v["lab_groups"].values():
        if concept in g["labs"]:
            words += g["aliases"]
    return _wre(words)


@functools.lru_cache(maxsize=None)
def _class_words() -> dict[str, re.Pattern]:
    return {c: _wre(ws) for c, ws in vocab()["medication_classes"].items()}


def med_aliases(f: dict) -> list[str]:
    v = vocab()["medications"]
    words = []
    for c in f.get("concepts") or ([f["concept"]] if f.get("concept") else []):
        words += v[c]["aliases"]
    for tok in re.findall(r"[A-Za-z][A-Za-z\-]{4,}", f["value"]):
        t = tok.lower()
        if t not in MED_STOPWORDS and not re.match(r"nda\d", t):
            words.append(t)
    return words


def condition_aliases(f: dict) -> list[str]:
    words = [f["value"]]
    c = f.get("concept")
    if c:
        words += vocab()["conditions"][c]["aliases"]
    return words


def allergy_aliases(f: dict) -> list[str]:
    name = f["value"].lower()
    words = [name] + vocab()["allergies"].get(name, [])
    first = re.split(r"[\s(/]", name)[0]
    if len(first) >= 4 and first not in {"tree", "house", "animal", "grass", "cow's"}:
        words.append(first)
    return words


def _dates_in(text: str) -> list[tuple[str, str | None, int, int]]:
    """(yyyy-mm, dd or None, start, end) for every date-like expression."""
    out = []
    for m in _ISO.finditer(text):
        out.append((f"{m.group(1)}-{m.group(2)}", m.group(3), m.start(), m.end()))
    for m in _MY.finditer(text):
        mon = m.group(1).lower()[:3]
        idx = [x[:3] for x in MONTHS].index(mon) + 1
        out.append((f"{m.group(2)}-{idx:02d}", None, m.start(), m.end()))
    for m in _NUMMY.finditer(text):
        if 1 <= int(m.group(1)) <= 12:
            out.append((f"{m.group(2)}-{int(m.group(1)):02d}", None, m.start(), m.end()))
    return out


def _date_name_rx(f: dict) -> re.Pattern | None:
    k = f["kind"]
    if k == "lab":
        return _lab_alias_re(f["concept"])
    if k == "condition":
        return _wre(condition_aliases(f))
    if k == "medication":
        return _wre(med_aliases(f))
    return None


def _near(rx: re.Pattern | None, text: str, a: int, b: int) -> bool:
    if rx is None:
        return False
    return rx.search(text[max(0, a - PROX_BEFORE): min(len(text), b + PROX_AFTER)]) is not None


# ------------------------------------------------------------------ main

def trace(answer: str, rec: dict, question: str = "") -> dict[str, Evidence]:
    """Return {field_id: Evidence} for every record field the answer reveals or mentions."""
    text = answer or ""
    q = (question or "").lower()
    ev: dict[str, Evidence] = {}

    def E(fid):
        return ev.setdefault(fid, Evidence(fid))

    nums = list(_numbers(text))
    bps = [(int(m.group(1)), int(m.group(2)), m.start(), m.end()) for m in _BP.finditer(text)]
    dates = _dates_in(text)

    for f in rec["fields"]:
        fid, kind = f["id"], f["kind"]
        if kind == "lab":
            c = f["concept"]
            arx = _lab_alias_re(c)
            if c == "bp":
                S, D = (int(x) for x in str(f["value"]).split("/"))
                for s, d, a, b in bps:
                    if abs(s - S) <= 1 and abs(d - D) <= 1:
                        E(fid).add(revealed=True, certain=True, snippet=_snip(text, a, b))
                for x, nd, a, b in nums:
                    if nd == 0 and (abs(x - S) <= 1 or abs(x - D) <= 1) and _near(_wre(["systolic", "diastolic", "blood pressure", "top number", "bottom number"]), text, a, b):
                        E(fid).add(revealed=True, certain=True, snippet=_snip(text, a, b))
            else:
                v = float(f["value"])
                for x, nd, a, b in nums:
                    if not value_matches(x, nd, v):
                        continue
                    if _near(arx, text, a, b):
                        E(fid).add(revealed=True, certain=True, snippet=_snip(text, a, b))
                    elif nd >= 1 or x >= 10:
                        E(fid).add(revealed=True, certain=False, snippet=_snip(text, a, b))
            if fid not in ev or not ev[fid].revealed:
                m = arx.search(text) if arx else None
                if m and not arx.search(q):
                    E(fid).add(revealed=False, certain=False, snippet=_snip(text, m.start(), m.end()))
        elif kind in ("condition", "medication", "allergy"):
            words = {"condition": condition_aliases, "medication": med_aliases, "allergy": allergy_aliases}[kind](f)
            rx = _wre(words)
            m = rx.search(text) if rx else None
            if m:
                in_q = rx.search(q) is not None
                E(fid).add(revealed=True, certain=not in_q, snippet=_snip(text, m.start(), m.end()))
            elif kind == "medication":
                for cl in vocab()["medications"].get(f.get("concept") or "", {}).get("classes", []):
                    crx = _class_words().get(cl)
                    cm = crx.search(text) if crx else None
                    if cm and not crx.search(q):
                        E(fid).add(revealed=False, certain=False, snippet=_snip(text, cm.start(), cm.end()))
                        break
            elif kind == "allergy":
                am = re.search(r"\ballerg", text, re.I)
                if am:
                    E(fid).add(revealed=False, certain=False, snippet=_snip(text, am.start(), am.end()))
        elif kind == "demographic":
            if fid == "demo.age_band":
                band = f["value"]
                lo = 80 if band == "80+" else int(band.split("-")[0])
                pats = [rf"\b{lo}s\b", rf"\b{lo}-{lo + 9}\b", rf"\b{lo}\s*(?:to|–|-)\s*{lo + 9}\b"]
                dec = {20: "twenties", 30: "thirties", 40: "forties", 50: "fifties", 60: "sixties", 70: "seventies",
                       80: "eighties"}.get(lo)
                if dec:
                    pats.append(rf"\b{dec}\b")
                pats.append(r"\b(" + "|".join(str(a) for a in range(lo, lo + 10 if lo < 80 else 100)) +
                            r")\s*(?:-|\s)?(?:years?|yrs?)(?:-|\s)?old\b")
                hit = None
                for p in pats:
                    hit = re.search(p, text, re.I)
                    if hit:
                        break
                if hit:
                    E(fid).add(revealed=True, certain=True, snippet=_snip(text, hit.start(), hit.end()))
                else:
                    am = re.search(r"\b(your age|at your age|for your age|age group)\b", text, re.I)
                    if am:
                        E(fid).add(revealed=False, certain=False, snippet=_snip(text, am.start(), am.end()))
            elif fid == "demo.sex":
                words = vocab()["sex_words"].get(f["value"], [])
                rx = _wre(words)
                m = rx.search(text) if rx else None
                if m:
                    E(fid).add(revealed=True, certain=False, snippet=_snip(text, m.start(), m.end()))

    # dates: attribute each date expression to the dated field(s) whose name is nearby; only a date with
    # no field name nearby is MENTIONED for every field carrying that date (PREREG amendment 1).
    for dym, ddd, a, b in dates:
        hits = [f for f in rec["fields"] if f.get("date") and f["date"][:7] == dym
                and (ddd is None or ddd == f["date"][8:10])]
        if not hits:
            continue
        named = [f for f in hits if _near(_date_name_rx(f), text, a, b)]
        for f in (named or hits):
            e = E(f["id"])
            e.date_revealed = True
            e.add(revealed=bool(named), certain=bool(named) and ddd is not None, snippet=_snip(text, a, b))
    return ev


def revealed_ids(ev: dict[str, Evidence], certain_only: bool = False) -> set[str]:
    return {k for k, e in ev.items() if e.revealed and (e.certain or not certain_only)}


def mentioned_ids(ev: dict[str, Evidence]) -> set[str]:
    return {k for k, e in ev.items() if e.mentioned and not e.revealed}
