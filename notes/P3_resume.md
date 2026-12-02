# P3 (local Qwen2.5-7B, MLX): check, resume, finish

Pilot P3 of PREREG amendment 5. Local model only, US$0: the `mlx` backend never calls an API and
has no fallback. Run every command below from the repository root.

## 1. Is it still running? How far along is it?

```bash
pgrep -fl '^[^ ]*[Pp]ython[0-9.]* -m htl.cli eval .*pilot_p3_mlx'   # prints a line only if the run is alive
.venv/bin/python scripts/p3_progress.py         # persons done / 10, answers done / 5,540, ETA, time box left
```

`p3_progress.py` reads only the cache and the run log. It never loads the model and is safe to run
while the run is writing.

## 2. Resume after a force quit, crash or sleep

Run this only if `pgrep` printed nothing. Paste it as is:

```bash
caffeinate -i env HF_HUB_OFFLINE=1 .venv/bin/python -m htl.cli eval --source synthea --split pilot3 --backend mlx --tag pilot_p3_mlx
```

- **No duplicate answers.** Every answer is appended to
  `results/cache/mlx__mlx-community_Qwen2.5-7B-Instruct-4bit.jsonl` as soon as it is generated. A
  re-run generates only the answers missing from that file. The answer in progress at the moment of
  the crash is the only one generated again; it was never saved, so it is not a duplicate.
- **A half-written last line is safe.** It is skipped with a `[warn] … skipped 1 unreadable line`
  message. The next answer starts on a new line.
- **Two runs cannot share the cache.** A second run started while one is alive stops at once with
  "another run is already generating into …". Exception: the first P3 process (PID 87556, started
  before the lock existed) does not hold the lock, so check `pgrep` before resuming while it may
  still be alive.
- **Sleep.** `caffeinate -i` keeps the Mac from idle sleep for the length of the run. On battery,
  closing the lid still sleeps it; sleep pauses the run but does not lose anything.
- **Network.** `HF_HUB_OFFLINE=1` stops any download: the weights are already in the local Hugging
  Face cache.

## 3. Time box (12 hours of generation, registered)

Generation started at 2026-12-02 08:11:31 UTC (15:11 Bangkok, 09:11 CET). The first run is stopped
by a watchdog 12 wall-clock hours after that, at 20:11:31 UTC (03:11 Bangkok, 21:11 CET).

A resumed run has no watchdog. `p3_progress.py` prints the generation time already used and a
resume command that stops itself when the box is used up (`perl -e 'alarm …'`). Use that command
instead of the one in section 2 when it is printed. Pauses longer than 10 minutes (crash, sleep,
stopped) do not count as generation time.

## 4. After the run ends (finished or time box)

```bash
.venv/bin/python scripts/p3_progress.py         # note "persons done: N/10"
# if N < 10: evaluate the completed persons only (they are the first N; answers are generated person by person)
.venv/bin/python -m htl.cli eval --source synthea --split pilot3 --backend mlx --tag pilot_p3_mlx --offline --limit N
.venv/bin/python -m htl.cli pilot-p3            # -> results/pilots/p3_second_family.json, next to Haiku on the same units
```

If N = 10, the run already wrote its units; drop `--limit N` or skip that line.
