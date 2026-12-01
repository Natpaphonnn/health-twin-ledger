"""Download a small NHANES 2017-2018 subset (CDC/NCHS public-use files) and build person records.

Data-use note (NCHS): use for statistical analysis only; make no attempt to learn the identity of any
respondent; do not link to other data. Raw files are written to data/raw/nhanes/ and derived records to
data/generated/ -- both git-ignored. Never commit them.
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from htl.config import load_config  # noqa: E402
from htl.download import fetch  # noqa: E402
from htl.nhanes import FILES, build_records  # noqa: E402
from htl.records import write_jsonl  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent


def main() -> None:
    cfg = load_config()["data"]["nhanes"]
    raw = ROOT / "data" / "raw" / "nhanes"
    for name in FILES:
        fetch(cfg["base_url"].format(name=name), raw / f"{name}.xpt", cfg["sha256"].get(name))
    records, info = build_records(raw, cfg["n_persons"], cfg["seed"])
    out = ROOT / "data" / "generated" / "nhanes_records.jsonl"
    write_jsonl(out, records)
    print(f"nhanes: {info['eligible']} eligible examined adults; wrote {info['chosen']} records to {out}")


if __name__ == "__main__":
    main()
