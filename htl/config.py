from __future__ import annotations

import functools
import os
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


@functools.lru_cache(maxsize=None)
def load_config(path: str | None = None) -> dict:
    import yaml

    p = Path(path) if path else ROOT / "config.yaml"
    with open(p) as f:
        return yaml.safe_load(f)


def load_env() -> None:
    """Load .env (if present) into os.environ without overriding existing variables."""
    env = ROOT / ".env"
    if not env.exists():
        return
    try:
        from dotenv import load_dotenv

        load_dotenv(env, override=False)
    except ImportError:  # minimal fallback parser
        for line in env.read_text().splitlines():
            line = line.strip()
            if line and not line.startswith("#") and "=" in line:
                k, v = line.split("=", 1)
                os.environ.setdefault(k.strip(), v.strip().strip('"').strip("'"))
