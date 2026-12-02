# 90-second video storyboard (screen capture)

Format: one screen recording of a terminal plus the GitHub page; voice-over by Nat. Every number shown
or spoken comes from `results/metrics.json` and is listed in `results/numbers_map.md` (table below).
Numbers are final: main run `synthea_eval_anthropic`, primary change rule **strict** (selected by
Cohen's κ against blind human labels, PREREG amendment 2 and its note of 2026-12-02).

| Time | Screen | Voice-over (draft) |
|---|---|---|
| 0–10 s | GitHub repo page: README title and one-line description | "Health twins answer questions from your whole record. For any one answer, which of your data did it use, and what did it reveal?" |
| 10–20 s | `PREREG.md`: commit date, §9 predictions, the amendments | "We pre-registered the definitions, thresholds and predictions before running anything, and every later change is a dated amendment." |
| 20–35 s | Terminal: `make demo` starts; then the example answer (e.g. an advice question) | "Here's a synthetic patient asking whether they can take ibuprofen. The twin answers, and lists its own sources." |
| 35–50 s | Ledger table: revealed / mention / cited columns; the "NOT in ledger but USED" block | "The ledger is computed from the answer and the person's own record. No extra AI calls, so anyone can recompute it. Then we check it: re-ask five times with each field removed or changed." |
| 50–62 s | README results table, Synthea eval: `selfcite` vs `hybrid` false-reassurance rate with CIs | "The twin's own citations miss 48 percent of the fields its answers actually depend on. Our ledger misses 45 percent. That's not a real improvement: we predicted one and didn't find it." |
| 62–72 s | Disclosure table; Q4 unnecessary-disclosure row | "And when asked to write a note for an employer that needs no health information, 58 percent of the notes revealed clinical details anyway." |
| 72–82 s | Reliability line: label instability | "Because the twin is random, we also report how often these labels flip: 29 percent of the 'used' labels are unstable with five samples. That's the honest error bar on 'verifiable'." |
| 82–90 s | `results/numbers_map.md` scrolling; then the run commands from the README | "Every number traces to a script and an output key. A few commands reproduce it, on synthetic and public data only." |

## Numbers used

| spoken | value [95 % CI] | key (`results/metrics.json → runs.synthea_eval_anthropic.metrics.…`) |
|---|---|---|
| "48 percent" | 0.48 [0.42, 0.54] | `ledger.selfcite.false_reassurance_rate` |
| "45 percent" | 0.45 [0.39, 0.51] | `ledger.hybrid.false_reassurance_rate` |
| "58 percent" | 0.58 [0.51, 0.65] | `disclosure.Q4.unnecessary_disclosure_rate` |
| "29 percent" | 0.29 | `flip.share_used_labels_unstable_gt_0.2` |

If a caption shows the CIs, use the values in this table. If someone asks about the other rule: under
the tolerant rule the two false-reassurance rates are 0.46 and 0.43
(`ledger_alt_rule.selfcite.false_reassurance_rate`, `ledger_alt_rule.hybrid.false_reassurance_rate`;
the README shows both rules). The Q4 rate does not depend on the rule.

Recording notes: use a terminal font of at least 16 pt; run `make demo` once beforehand so it is
fast; crop to 1920×1080. Keep the video to 60–90 s.
