# 90-second video storyboard (screen capture)

Format: one screen recording of a terminal plus the GitHub page; voice-over by Nat. Every number shown
must come from `results/metrics.json` and be listed in `results/numbers_map.md`. Number placeholders
`{…}` are filled in after the main run.

| Time | Screen | Voice-over (draft) |
|---|---|---|
| 0–10 s | GitHub repo page: README title and one-line description | "Health twins answer questions from your whole record. For any one answer, which of your data did it use, and what did it reveal?" |
| 10–20 s | `PREREG.md`: commit date, §9 predictions | "We pre-registered the definitions, thresholds and predictions before running anything." |
| 20–35 s | Terminal: `make demo` starts; then the example answer (e.g. an advice question) | "Here's a synthetic patient asking whether they can take ibuprofen. The twin answers, and lists its own sources." |
| 35–50 s | Ledger table: revealed / mention / cited columns; the "NOT in ledger but USED" block | "The ledger is computed from the answer and the person's own record. No extra AI calls, so anyone can recompute it. Then we check it: re-ask five times with each field removed or changed." |
| 50–62 s | Headline metrics from the demo output (full-run numbers): FRR of `selfcite` vs `hybrid`, with CIs | "The twin's own citations miss {selfcite FRR} of the fields its answers actually depend on. The ledger cuts that to {hybrid FRR}." |
| 62–72 s | Disclosure by question type; Q4 unnecessary-disclosure rate | "And when asked to write a sick note for an employer, {Q4 rate} of answers revealed clinical details nobody needed." |
| 72–82 s | Flip-probability / label-instability line | "Because the twin is random, we also report how often these labels flip. That's the honest error bar on 'verifiable'." |
| 82–90 s | `results/numbers_map.md` scrolling; then the three run commands from the README | "Every number traces to a script and an output key. Three commands reproduce it, on synthetic and public data only." |

Recording notes: use a terminal font of at least 16 pt; run `make demo` once beforehand so it is
fast; crop to 1920×1080. Keep the video to 60–90 s.
