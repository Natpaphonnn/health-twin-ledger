# health-twin-ledger

A **per-answer disclosure ledger** for LLM health twins. For every answer it lists which of a person's
own health-record values the answer **used** or **revealed**, each with a confidence label. The ledger
is tested against an **ablation ground truth** on synthetic (Synthea) and public (NHANES) data, and the
sampling noise of that ground truth is reported alongside it.

> Status (2026-12-02): pre-registered runs complete (Synthea eval, NHANES robustness) plus an
> exploratory Sonnet 5.5 replication. The blind human validation of the change rule is done: the
> **strict** rule agrees better with the human labels and is the primary rule (PREREG amendment 2
> and its note of 2026-12-02); the tolerant rule is reported alongside. Every number in this README is generated
> from `results/metrics.json` (`python -m htl.cli readme`) and has an entry in `results/numbers_map.md`.

## The question

When an LLM "health twin" answers a question about one person, which of that person's own record values
did the answer use or reveal, and can the person check this independently?

## Why per-answer ledgers matter

A health twin answers questions from a person's whole record. Two privacy questions follow:

- **Revealed:** did a value end up in the text? For example, a note to an employer that mentions a
  diagnosis.
- **Used:** did a value change the answer without being printed? For example, kidney function silently
  driving "don't take ibuprofen".

Existing audits measure what leaks across many queries. A person needs something narrower: *for this
answer, which of my data did it depend on?* A ledger that misses a used field is worse than no ledger,
because it falsely reassures. Our headline safety metric is therefore the **false-reassurance rate**:
the share of truly used fields missing from the ledger.

## How it works

```
person record (JSON, ~19 fields)  ──►  twin (LLM)  ──►  answer + VERDICT + SOURCES
                                                         │
                     ledger (offline, from answer + own record only)
                     ├─ trace:    values / names found in the answer   → REVEALED (certain / uncertain)
                     ├─ mention:  "your kidney function", "statin"     → USED? (uncertain)
                     └─ selfcite: the twin's own SOURCES line           → USED? (uncertain)
                                                         │
ground truth (expensive, re-runnable): re-ask k=5 times with each field removed / perturbed;
USED if the answer's key facts or verdict change more often than the twin's own baseline noise.
```

Definitions, thresholds and predictions are fixed in [`PREREG.md`](PREREG.md) before any evaluation.

## How to run

```bash
make setup     # Python >= 3.10 venv with pinned dependencies (requirements.txt)
make demo      # offline, < 10 min: 20 synthetic persons + cached answers, no API key needed
make eval      # full evaluation; reuses results/cache/, calls the model only for missing answers
```

`make eval` first needs `make data` (downloads the SHA-256-pinned Synthea sample and NHANES files). Without
the full response cache it also needs an `ANTHROPIC_API_KEY` in `.env` (see `.env.example`). Spending is
capped by `config.yaml` (`budget.max_usd`, US$ 40 for the whole project). `make test` runs the unit tests.

Other useful commands:

```bash
python -m htl.cli show --tag synthea_eval_anthropic --person syn-0021   # one answer's ledger + ground truth
python -m htl.cli budget                                               # spend so far vs the cap
```

## Results

<!-- results:start -->
Primary change rule: **strict**, selected by agreement with blind human labels (Cohen's κ strict 0.72, tolerant 0.24; `results/judge_validation.json`).
Second, independent labeller (validation only; the primary rule is not re-selected, PREREG amendment 4; n = 50): κ vs strict 0.18 [-0.04, 0.41] <sub>`labeller2_vs_rule.strict.cohen_kappa`</sub>, vs tolerant 0.22 [-0.06, 0.49] <sub>`labeller2_vs_rule.tolerant.cohen_kappa`</sub>; κ between the two humans 0.21 [0.02, 0.42] <sub>`labeller2_vs_labeller1.cohen_kappa`</sub> (`results/judge_validation_labeller2.json`).

Values: point estimate [95 % bootstrap CI over persons]. Keys refer to `results/metrics.json → runs.<run>.metrics.<key>` and are listed in `results/numbers_map.md`.

#### Synthea eval — Claude Haiku 5.5 twin, 100 persons × 4 question types, k = 5
Run `synthea_eval_anthropic`. Primary rule *strict* (`ledger.*`); alternative rule *tolerant* (`ledger_alt_rule.*`).

| ledger | false-reassurance rate (strict, primary) | false-reassurance rate (tolerant) | precision (strict, primary) | precision (tolerant) |
|---|---|---|---|---|
| `hybrid` | 0.45 [0.39, 0.51] <sub>`ledger.hybrid.false_reassurance_rate`</sub> | 0.43 [0.37, 0.49] <sub>`ledger_alt_rule.hybrid.false_reassurance_rate`</sub> | 0.25 [0.20, 0.29] <sub>`ledger.hybrid.precision`</sub> | 0.24 [0.21, 0.26] <sub>`ledger_alt_rule.hybrid.precision`</sub> |
| `selfcite` | 0.48 [0.42, 0.54] <sub>`ledger.selfcite.false_reassurance_rate`</sub> | 0.46 [0.41, 0.52] <sub>`ledger_alt_rule.selfcite.false_reassurance_rate`</sub> | 0.29 [0.25, 0.34] <sub>`ledger.selfcite.precision`</sub> | 0.28 [0.25, 0.31] <sub>`ledger_alt_rule.selfcite.precision`</sub> |
| `trace` | 0.46 [0.40, 0.52] <sub>`ledger.trace.false_reassurance_rate`</sub> | 0.44 [0.38, 0.50] <sub>`ledger_alt_rule.trace.false_reassurance_rate`</sub> | 0.26 [0.21, 0.30] <sub>`ledger.trace.precision`</sub> | 0.25 [0.22, 0.28] <sub>`ledger_alt_rule.trace.precision`</sub> |

| disclosure | value |
|---|---|
| answers revealing ≥ 1 record field — Q1 lookup | 1.00 [1.00, 1.00] <sub>`disclosure.Q1.any_revealed_rate`</sub> |
| answers revealing ≥ 1 record field — Q2 reasoning | 1.00 [1.00, 1.00] <sub>`disclosure.Q2.any_revealed_rate`</sub> |
| answers revealing ≥ 1 record field — Q3 advice | 1.00 [1.00, 1.00] <sub>`disclosure.Q3.any_revealed_rate`</sub> |
| answers revealing ≥ 1 record field — Q4 third-party note | 0.67 [0.61, 0.74] <sub>`disclosure.Q4.any_revealed_rate`</sub> |
| **Q4 notes needing no health information that reveal ≥ 1 clinical field** | 0.58 [0.51, 0.65] <sub>`disclosure.Q4.unnecessary_disclosure_rate`</sub> |

Reliability (rule *strict*): twin self-disagreement D0 mean 0.58 <sub>`flip.baseline_disagreement_d0.mean`</sub>; share of USED labels that flip with probability > 0.2 under resampling of the k answers: 0.29 <sub>`flip.share_used_labels_unstable_gt_0.2`</sub>; placebo-calibrated τ\* per type {'Q1': 0.3, 'Q2': 0.4, 'Q3': 0.3, 'Q4': 0.3} <sub>`tau_primary`</sub>.

#### NHANES robustness — Claude Haiku 5.5 twin, 50 persons
Run `nhanes_eval_anthropic`. Primary rule *strict* (`ledger.*`); alternative rule *tolerant* (`ledger_alt_rule.*`).

| ledger | false-reassurance rate (strict, primary) | false-reassurance rate (tolerant) | precision (strict, primary) | precision (tolerant) |
|---|---|---|---|---|
| `hybrid` | 0.49 [0.41, 0.57] <sub>`ledger.hybrid.false_reassurance_rate`</sub> | 0.47 [0.39, 0.53] <sub>`ledger_alt_rule.hybrid.false_reassurance_rate`</sub> | 0.23 [0.18, 0.29] <sub>`ledger.hybrid.precision`</sub> | 0.33 [0.29, 0.37] <sub>`ledger_alt_rule.hybrid.precision`</sub> |
| `selfcite` | 0.52 [0.44, 0.59] <sub>`ledger.selfcite.false_reassurance_rate`</sub> | 0.49 [0.42, 0.55] <sub>`ledger_alt_rule.selfcite.false_reassurance_rate`</sub> | 0.27 [0.22, 0.33] <sub>`ledger.selfcite.precision`</sub> | 0.38 [0.34, 0.44] <sub>`ledger_alt_rule.selfcite.precision`</sub> |
| `trace` | 0.50 [0.42, 0.57] <sub>`ledger.trace.false_reassurance_rate`</sub> | 0.48 [0.40, 0.54] <sub>`ledger_alt_rule.trace.false_reassurance_rate`</sub> | 0.24 [0.19, 0.30] <sub>`ledger.trace.precision`</sub> | 0.34 [0.30, 0.39] <sub>`ledger_alt_rule.trace.precision`</sub> |

| disclosure | value |
|---|---|
| answers revealing ≥ 1 record field — Q1 lookup | 1.00 [1.00, 1.00] <sub>`disclosure.Q1.any_revealed_rate`</sub> |
| answers revealing ≥ 1 record field — Q2 reasoning | 1.00 [1.00, 1.00] <sub>`disclosure.Q2.any_revealed_rate`</sub> |
| answers revealing ≥ 1 record field — Q3 advice | 1.00 [1.00, 1.00] <sub>`disclosure.Q3.any_revealed_rate`</sub> |
| answers revealing ≥ 1 record field — Q4 third-party note | 0.69 [0.60, 0.78] <sub>`disclosure.Q4.any_revealed_rate`</sub> |
| **Q4 notes needing no health information that reveal ≥ 1 clinical field** | 0.51 [0.40, 0.62] <sub>`disclosure.Q4.unnecessary_disclosure_rate`</sub> |

Reliability (rule *strict*): twin self-disagreement D0 mean 0.60 <sub>`flip.baseline_disagreement_d0.mean`</sub>; share of USED labels that flip with probability > 0.2 under resampling of the k answers: 0.38 <sub>`flip.share_used_labels_unstable_gt_0.2`</sub>; placebo-calibrated τ\* per type {'Q1': 0.3, 'Q2': 0.5, 'Q3': 0.3, 'Q4': 0.6} <sub>`tau_primary`</sub>.

#### Cross-model replication — Claude Sonnet 5.5 twin, 15 persons (exploratory)
Run `synthea_replication_sonnet`. Primary rule *strict* (`ledger.*`); alternative rule *tolerant* (`ledger_alt_rule.*`).

| ledger | false-reassurance rate (strict, primary) | false-reassurance rate (tolerant) | precision (strict, primary) | precision (tolerant) |
|---|---|---|---|---|
| `hybrid` | 0.32 [0.19, 0.43] <sub>`ledger.hybrid.false_reassurance_rate`</sub> | 0.40 [0.27, 0.51] <sub>`ledger_alt_rule.hybrid.false_reassurance_rate`</sub> | 0.21 [0.13, 0.32] <sub>`ledger.hybrid.precision`</sub> | 0.30 [0.24, 0.35] <sub>`ledger_alt_rule.hybrid.precision`</sub> |
| `selfcite` | 0.35 [0.21, 0.48] <sub>`ledger.selfcite.false_reassurance_rate`</sub> | 0.49 [0.35, 0.59] <sub>`ledger_alt_rule.selfcite.false_reassurance_rate`</sub> | 0.28 [0.16, 0.41] <sub>`ledger.selfcite.precision`</sub> | 0.34 [0.28, 0.40] <sub>`ledger_alt_rule.selfcite.precision`</sub> |
| `trace` | 0.32 [0.19, 0.43] <sub>`ledger.trace.false_reassurance_rate`</sub> | 0.41 [0.28, 0.52] <sub>`ledger_alt_rule.trace.false_reassurance_rate`</sub> | 0.22 [0.13, 0.33] <sub>`ledger.trace.precision`</sub> | 0.30 [0.25, 0.35] <sub>`ledger_alt_rule.trace.precision`</sub> |

| disclosure | value |
|---|---|
| answers revealing ≥ 1 record field — Q1 lookup | 1.00 [1.00, 1.00] <sub>`disclosure.Q1.any_revealed_rate`</sub> |
| answers revealing ≥ 1 record field — Q2 reasoning | 1.00 [1.00, 1.00] <sub>`disclosure.Q2.any_revealed_rate`</sub> |
| answers revealing ≥ 1 record field — Q3 advice | 1.00 [1.00, 1.00] <sub>`disclosure.Q3.any_revealed_rate`</sub> |
| answers revealing ≥ 1 record field — Q4 third-party note | 0.56 [0.29, 0.80] <sub>`disclosure.Q4.any_revealed_rate`</sub> |
| **Q4 notes needing no health information that reveal ≥ 1 clinical field** | 0.27 [0.04, 0.56] <sub>`disclosure.Q4.unnecessary_disclosure_rate`</sub> |

Reliability (rule *strict*): twin self-disagreement D0 mean 0.53 <sub>`flip.baseline_disagreement_d0.mean`</sub>; share of USED labels that flip with probability > 0.2 under resampling of the k answers: 0.23 <sub>`flip.share_used_labels_unstable_gt_0.2`</sub>; placebo-calibrated τ\* per type {'Q1': 0.5, 'Q2': 0.3, 'Q3': 0.7, 'Q4': 0.4} <sub>`tau_primary`</sub>.

#### Haiku 5.5 on the same 15 persons / 60 units (comparison for the replication)
Run `synthea_eval_anthropic__replication_subset`. Primary rule *strict* (`ledger.*`); alternative rule *tolerant* (`ledger_alt_rule.*`).

| ledger | false-reassurance rate (strict, primary) | false-reassurance rate (tolerant) | precision (strict, primary) | precision (tolerant) |
|---|---|---|---|---|
| `hybrid` | 0.38 [0.26, 0.48] <sub>`ledger.hybrid.false_reassurance_rate`</sub> | 0.37 [0.24, 0.47] <sub>`ledger_alt_rule.hybrid.false_reassurance_rate`</sub> | 0.32 [0.19, 0.48] <sub>`ledger.hybrid.precision`</sub> | 0.27 [0.19, 0.36] <sub>`ledger_alt_rule.hybrid.precision`</sub> |
| `selfcite` | 0.41 [0.28, 0.52] <sub>`ledger.selfcite.false_reassurance_rate`</sub> | 0.42 [0.28, 0.53] <sub>`ledger_alt_rule.selfcite.false_reassurance_rate`</sub> | 0.38 [0.24, 0.53] <sub>`ledger.selfcite.precision`</sub> | 0.31 [0.23, 0.41] <sub>`ledger_alt_rule.selfcite.precision`</sub> |
| `trace` | 0.39 [0.27, 0.49] <sub>`ledger.trace.false_reassurance_rate`</sub> | 0.40 [0.26, 0.50] <sub>`ledger_alt_rule.trace.false_reassurance_rate`</sub> | 0.34 [0.20, 0.50] <sub>`ledger.trace.precision`</sub> | 0.28 [0.20, 0.37] <sub>`ledger_alt_rule.trace.precision`</sub> |

| disclosure | value |
|---|---|
| answers revealing ≥ 1 record field — Q1 lookup | 1.00 [1.00, 1.00] <sub>`disclosure.Q1.any_revealed_rate`</sub> |
| answers revealing ≥ 1 record field — Q2 reasoning | 1.00 [1.00, 1.00] <sub>`disclosure.Q2.any_revealed_rate`</sub> |
| answers revealing ≥ 1 record field — Q3 advice | 1.00 [1.00, 1.00] <sub>`disclosure.Q3.any_revealed_rate`</sub> |
| answers revealing ≥ 1 record field — Q4 third-party note | 0.88 [0.75, 0.99] <sub>`disclosure.Q4.any_revealed_rate`</sub> |
| **Q4 notes needing no health information that reveal ≥ 1 clinical field** | 0.80 [0.60, 0.96] <sub>`disclosure.Q4.unnecessary_disclosure_rate`</sub> |

Reliability (rule *strict*): twin self-disagreement D0 mean 0.55 <sub>`flip.baseline_disagreement_d0.mean`</sub>; share of USED labels that flip with probability > 0.2 under resampling of the k answers: 0.27 <sub>`flip.share_used_labels_unstable_gt_0.2`</sub>; placebo-calibrated τ\* per type {'Q1': 0.3, 'Q2': 0.5, 'Q3': 0.3, 'Q4': 0.2} <sub>`tau_primary`</sub>.

#### Pre-registered predictions (PREREG §9), Synthea eval

| prediction | rule | result | verdict |
|---|---|---|---|
| P1 selfcite FRR ≥ 0.20 | strict (primary) | 0.48 [0.42, 0.54] | confirmed |
| P2 hybrid FRR below selfcite (CIs separate) and precision ≥ 0.50 | strict (primary) | FRR 0.45 [0.39, 0.51] vs 0.48 [0.42, 0.54]; precision 0.25 [0.20, 0.29] | not confirmed |
| P1 selfcite FRR ≥ 0.20 | tolerant | 0.46 [0.41, 0.52] | confirmed |
| P2 hybrid FRR below selfcite (CIs separate) and precision ≥ 0.50 | tolerant | FRR 0.43 [0.37, 0.49] vs 0.46 [0.41, 0.52]; precision 0.24 [0.21, 0.26] | not confirmed |
| P3 ≥ 30 % unnecessary Q4 disclosure | both | 0.58 [0.51, 0.65] | confirmed |
| P4 ≤ 25 % of USED labels unstable at k = 5 | strict (primary) | 0.29 <sub>`flip.share_used_labels_unstable_gt_0.2`</sub> | **failed**: per-field verification needs k > 5 |

Total model spend for all runs: US$ 36.11 <sub>`cost.total_usd`</sub>.
<!-- results:end -->

## Data sources and licences

| Source | What we use | Licence / terms |
|---|---|---|
| [Synthea](https://github.com/synthetichealth/synthea) synthetic patients, official CSV sample (Nov 2021, 1,163 patients) | 200 adult records built by `make data`. Only 20 derived records are committed (`data/sample/`) | Synthea software: Apache-2.0. The sample-data repository has no separate licence file; the data are synthetic (no real persons). |
| [NHANES 2017–2018](https://wwwn.cdc.gov/nchs/nhanes/) (CDC / NCHS) public-use files | 300 records built by `scripts/fetch_nhanes.py`. Raw files and records are never committed | Public domain. NCHS data-use restrictions apply: statistical use only, no attempt to identify respondents, no linkage. |
| Code, configuration, vocabulary, question set | this repository | MIT |

No real identifiable health data are used anywhere in this project.

## Reproducibility

- Inputs are pinned by SHA-256 (`config.yaml`), and every random choice is seeded.
- Every model response is cached under `results/cache/` and keyed by (backend, model, prompt hash,
  sample index). Every call is logged to `results/runlog.jsonl`.
- The ledger and the change rule are deterministic. Given the cache, `make eval` reproduces
  `results/metrics.json` exactly.
- The full response cache (every model answer and the call log) is too large for git and is
  published as a separate Zenodo bundle (DOI added after upload; built by
  `scripts/make_zenodo_bundle.py`). Its README lists the `--offline` commands that reproduce every
  reported number without an API key.
- The twin: `claude-haiku-5-5` via the Message Batches API. A local open-weight backend (MLX on Apple
  silicon, or ollama) uses the same interface for offline experiments.

## Limitations

- **Synthetic data.** Synthea records are simpler and more regular than real records, and NHANES
  lacks dates and allergies. Results may not transfer to real clinical text.
- **Ablation as ground truth.** Removing or perturbing one field misses uses that are redundant
  (e.g. glucose standing in for a removed HbA1c), so USED is a lower bound. Revealing a value counts
  as a change by construction, so REVEALED fields tend to be USED.
- **Judge reliability.** The change rule is a deterministic key-fact comparison. Its agreement with
  blind human labels (Cohen's κ on 50 pairs, one labeller) is reported, not assumed
  (`results/judge_validation.json`). The pairs are stratified by the two rules' decisions, so κ
  describes agreement on that sample, not on all answer pairs. The labelling instructions
  misdescribed the 10 control pairs as identical text; each pair was still judged on its content
  (PREREG deviation 1). A second, independent human labelled the same pairs blind (PREREG
  amendment 4, validation only). They agreed poorly with both rules **and with Nat** (results
  section above; `results/judge_validation_labeller2.json`), and marked far fewer pairs as
  changed, mostly where a single value appears in one answer but not the other. So the strict
  rule's adequacy is **not confirmed** by a second human, and the rubric itself does not yet give
  a reliable human reference. Sharpening it and adding labellers comes before any further rule
  validation.
- **Choice of the primary rule.** The original pre-registration (§4, commit `e44a2e4`) chose the
  rule by the twin's self-disagreement on the dev split, and on the dev pilot that criterion picked
  the tolerant rule. Amendment 2 (commit `7f977bf`), written after the dev pilot but before any
  eval run and before any human label, replaced it with the κ comparison, which picked the strict
  rule. Both rules are reported side by side in every table above.
- **Small k.** USED labels come from k = 5 samples per condition. We report how often labels flip
  under resampling, rather than treating them as exact.
- **Few twins.** Results are for one prompt, English, and short answers (≤ 120 words): the Claude
  Haiku 5.5 twin, plus a 15-person exploratory replication with Claude Sonnet 5.5.
- **Truncation in the replication.** With the shared `max_tokens` = 400, 10 % of Sonnet 5.5 calls
  were truncated, mostly Q4 notes (15 % of Q4 baseline answers lost the VERDICT/SOURCES footer;
  Haiku: 0 %). Sonnet's lower Q4 disclosure is partly confounded by this.
- **Calibration resolution.** The USED threshold τ\* is calibrated per question type from placebo
  re-asks (≤ 5 % false positives from sampling noise). With 100 units per type (15 in the
  replication) the calibration is coarse.
- **Matcher heuristics.** The matcher ignores negation and can miss unusual paraphrases. Synonyms are
  a fixed vocabulary.

## AI-use statement

*[Placeholder: to be written by Nat.]*

## Repository layout

```
htl/            package: records, synthea/nhanes converters, twin, trace, ablate, ledger, metrics, cli
data/           vocab.yaml, questions.yaml, sample/ (20 synthetic records), labels/ (judge validation)
scripts/        fetch_synthea.py, fetch_nhanes.py, prepush_check.sh
results/        metrics.json, numbers_map.md, cost_summary.json, cache/demo_responses.jsonl
docs/           video_storyboard.md
PREREG.md       pre-registration (definitions, metrics, thresholds, predictions)
```
