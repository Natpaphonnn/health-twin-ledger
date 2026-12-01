"""Small download helper with SHA-256 pinning (stdlib only)."""
from __future__ import annotations

import hashlib
import sys
import urllib.request
from pathlib import Path

USER_AGENT = "health-twin-ledger research prototype (https://github.com/Natpaphonnn/health-twin-ledger)"


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def fetch(url: str, dest: Path, expected_sha256: str | None = None) -> Path:
    """Download url to dest unless a file with the expected hash already exists."""
    dest = Path(dest)
    dest.parent.mkdir(parents=True, exist_ok=True)
    if dest.exists() and (expected_sha256 is None or sha256(dest) == expected_sha256):
        return dest
    print(f"  downloading {url}", file=sys.stderr)
    req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
    tmp = dest.with_suffix(dest.suffix + ".part")
    with urllib.request.urlopen(req, timeout=120) as r, open(tmp, "wb") as f:
        while chunk := r.read(1 << 20):
            f.write(chunk)
    got = sha256(tmp)
    if expected_sha256 and got != expected_sha256:
        tmp.unlink()
        raise SystemExit(
            f"SHA-256 mismatch for {url}\n  expected {expected_sha256}\n  got      {got}\n"
            "The upstream file changed; results may not reproduce. Stop and check before continuing."
        )
    tmp.rename(dest)
    return dest
