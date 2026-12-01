"""Download the official Synthea CSV sample (pinned by SHA-256) and build person records.

Outputs (git-ignored):  data/raw/synthea/...           raw download
                        data/generated/synthea_records.jsonl
Committed demo sample:  data/sample/syn-*.json (20 persons, chosen from the evaluation split)
"""
from __future__ import annotations

import argparse
import json
import sys
import zipfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from htl.config import load_config  # noqa: E402
from htl.download import fetch  # noqa: E402
from htl.records import write_jsonl  # noqa: E402
from htl.synthea import build_records  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--write-sample", action="store_true", help="(re)write data/sample/ (maintainers only)")
    args = ap.parse_args()
    cfg = load_config()["data"]["synthea"]
    raw = ROOT / "data" / "raw" / "synthea"
    z = fetch(cfg["url"], raw / Path(cfg["url"]).name, cfg["sha256"])
    out_dir = raw / "csv"
    if not (out_dir / "patients.csv").exists():
        with zipfile.ZipFile(z) as zf:
            for m in zf.namelist():
                if m.endswith(".csv"):
                    target = out_dir / Path(m).name
                    target.parent.mkdir(parents=True, exist_ok=True)
                    target.write_bytes(zf.read(m))
    records, info = build_records(out_dir, cfg["n_persons"], cfg["seed"])
    gen = ROOT / "data" / "generated"
    write_jsonl(gen / "synthea_records.jsonl", records)
    (gen / "synthea_idmap.json").write_text(json.dumps(info["idmap"], indent=1))
    print(f"synthea: {info['eligible']} eligible adults with chronic conditions; wrote {info['chosen']} records "
          f"to {gen / 'synthea_records.jsonl'}")
    if args.write_sample:
        from htl.splits import split_persons

        split = split_persons([r["person_id"] for r in records], load_config())
        sample_ids = set(split["sample"])
        sdir = ROOT / "data" / "sample"
        for old in sdir.glob("syn-*.json"):
            old.unlink()
        for r in records:
            if r["person_id"] in sample_ids:
                (sdir / f"{r['person_id']}.json").write_text(json.dumps(r, indent=1, sort_keys=True) + "\n")
        print(f"wrote {len(sample_ids)} sample records to {sdir}")


if __name__ == "__main__":
    main()
