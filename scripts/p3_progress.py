"""Progress of pilot P3 (local MLX run, PREREG amendment 5): persons done / 10, answers done / planned, ETA.

Reads only the answer cache and results/runlog.jsonl; never loads or calls a model. Safe to run while the
P3 run is writing (a half-written last line is skipped with a warning).

    .venv/bin/python scripts/p3_progress.py
"""
from __future__ import annotations

import sys
from datetime import datetime
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from htl.config import load_config  # noqa: E402
from htl.run import plan, select_persons  # noqa: E402
from htl.twin import RUNLOG, Twin, read_jsonl  # noqa: E402

BOX_S, GAP_S = 12 * 3600, 600


def main() -> None:
    cfg = load_config()
    twin = Twin(cfg, backend="mlx", offline=True, verbose=False)
    persons = select_persons("synthea", "pilot3", cfg)
    done_p, tot, done = 0, 0, 0
    rows = []
    for p in persons:
        _, reqs = plan([p], cfg, twin)
        keys = {r.key for r in reqs}
        d = sum(twin.cache.get(k) is not None for k in keys)
        tot += len(keys)
        done += d
        done_p += d == len(keys)
        rows.append(f"  {p['person_id']}: {d}/{len(keys)}")
    ts = [datetime.fromisoformat(r["ts"]) for r in (read_jsonl(RUNLOG) if RUNLOG.exists() else [])
          if r.get("backend") == "mlx" and r.get("model") == twin.model]
    print(f"model {twin.model} (local, US$0)")
    print("\n".join(rows))
    print(f"persons done: {done_p}/{len(persons)}   answers done: {done}/{tot} ({100 * done / tot:.1f}%)")
    if len(ts) > 50:
        last = ts[-200:]
        rate = (len(last) - 1) / max((last[-1] - last[0]).total_seconds(), 1)
        print(f"rate (last {len(last)} answers): {rate:.2f}/s   ETA: ~{(tot - done) / rate / 60:.0f} min "
              f"of generation   last answer at {ts[-1].isoformat()}")
        # time box (PREREG amendment 5): 12 h of generation; gaps > 10 min (crash, sleep, stopped) do not count
        gen = sum((b - a).total_seconds() for a, b in zip(ts, ts[1:])
                  if (b - a).total_seconds() <= GAP_S)
        left = BOX_S - gen
        print(f"generation time used: {gen / 3600:.2f} h of {BOX_S / 3600:.0f} h  ->  {max(left, 0) / 3600:.2f} h left "
              f"(first answer {ts[0].isoformat()})")
        if done < tot:
            print("resume command with the remaining time box (see notes/P3_resume.md):")
            print(f"  caffeinate -i perl -e 'alarm shift; exec @ARGV' {max(int(left), 0)} env HF_HUB_OFFLINE=1 "
                  f".venv/bin/python -m htl.cli eval --source synthea --split pilot3 --backend mlx --tag pilot_p3_mlx")


if __name__ == "__main__":
    main()
