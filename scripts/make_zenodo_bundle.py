#!/usr/bin/env python3
"""Build the Zenodo bundle of the full model-response cache (git-ignored folder zenodo_bundle/).

    .venv/bin/python scripts/make_zenodo_bundle.py

Contents of zenodo_bundle/health-twin-ledger-cache/:
  cache/anthropic__claude-haiku-5-5.jsonl.gz    every Haiku 5.5 answer (dev pilot, Synthea eval, NHANES)
  cache/anthropic__claude-sonnet-5-5.jsonl.gz   every Sonnet 5.5 answer (replication)
  runlog.jsonl.gz                               one row per model call: tokens, cost, stop reason
  manifest.json                                 code commit, sizes, entry counts, SHA-256 (gz and unpacked)
  SHA256SUMS                                    `shasum -a 256 -c SHA256SUMS` checks the bundle files
  README.md                                     what it is and how to reproduce every reported number

Not included: results/batches/ (account batch ids, not needed), the mock cache (tests only), and any
input record (records are rebuilt from the pinned public sources by `make data`). gzip output is
deterministic (mtime 0), so rebuilding the bundle from the same cache gives identical files.
"""
from __future__ import annotations

import gzip
import hashlib
import json
import shutil
import subprocess
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "zenodo_bundle" / "health-twin-ledger-cache"
FILES = [("results/cache/anthropic__claude-haiku-5-5.jsonl", "cache/anthropic__claude-haiku-5-5.jsonl.gz"),
         ("results/cache/anthropic__claude-sonnet-5-5.jsonl", "cache/anthropic__claude-sonnet-5-5.jsonl.gz"),
         ("results/cache/mlx__mlx-community_Qwen2.5-7B-Instruct-4bit.jsonl",
          "cache/mlx__mlx-community_Qwen2.5-7B-Instruct-4bit.jsonl.gz"),
         ("results/runlog.jsonl", "runlog.jsonl.gz")]
REPO = "https://github.com/Natpaphonnn/health-twin-ledger"


def sha256(p: Path) -> str:
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""):
            h.update(b)
    return h.hexdigest()


def gz(src: Path, dst: Path) -> None:
    dst.parent.mkdir(parents=True, exist_ok=True)
    with open(src, "rb") as fi, open(dst, "wb") as raw, \
            gzip.GzipFile(filename="", mode="wb", fileobj=raw, mtime=0, compresslevel=9) as fo:
        shutil.copyfileobj(fi, fo, 1 << 20)


def counts(src: Path) -> dict:
    by = Counter()
    with open(src) as f:
        for line in f:
            if line.strip():
                try:
                    r = json.loads(line)
                except json.JSONDecodeError:  # e.g. a last line cut off by a force quit; the code skips it too
                    by["unreadable_line_skipped_by_loader"] += 1
                    continue
                person = (r.get("meta") or {}).get("person") or r.get("meta_person") or ""
                src_ = ("nhanes" if person.startswith("nh") else "synthea" if person.startswith("syn")
                        else "smoke_test" if (r.get("meta") or {}).get("smoke") or r.get("meta_smoke") else "other")
                by[f"{r.get('backend')}:{r.get('model')}:{src_}"] += 1
    return dict(sorted(by.items()))


def main() -> None:
    git = lambda *a: subprocess.check_output(["git", *a], cwd=ROOT, text=True).strip()
    if git("status", "--porcelain", "--untracked-files=no"):
        raise SystemExit("commit your changes first: the manifest records the code commit")
    commit = git("rev-parse", "HEAD")
    if OUT.exists():
        shutil.rmtree(OUT)
    OUT.mkdir(parents=True)
    files = []
    for src, rel in FILES:
        s, d = ROOT / src, OUT / rel
        gz(s, d)
        files.append({"path": rel, "unpack_to": src, "bytes_gz": d.stat().st_size, "sha256_gz": sha256(d),
                      "bytes": s.stat().st_size, "sha256": sha256(s), "rows_by_backend_model_source": counts(s)})
        print(f"{rel}: {s.stat().st_size / 1e6:.1f} MB -> {d.stat().st_size / 1e6:.1f} MB")
    metrics = ROOT / "results" / "metrics.json"
    manifest = {"name": "health-twin-ledger model-response cache", "code": REPO, "code_commit": commit,
                "metrics_json_sha256_at_commit": sha256(metrics),
                "total_usd": json.loads(metrics.read_text())["cost"]["total_usd"], "files": files}
    (OUT / "manifest.json").write_text(json.dumps(manifest, indent=1) + "\n")
    (OUT / "SHA256SUMS").write_text("".join(f"{f['sha256_gz']}  {f['path']}\n" for f in files)
                                    + f"{sha256(OUT / 'manifest.json')}  manifest.json\n")
    readme = (ROOT / "scripts" / "zenodo_README.md").read_text().replace("{COMMIT}", commit) \
        .replace("{TOTAL_USD}", f"{manifest['total_usd']:.2f}")
    (OUT / "README.md").write_text(readme)
    print(f"bundle written to {OUT} (code commit {commit[:7]})")


if __name__ == "__main__":
    main()
