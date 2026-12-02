# Pre-registration — health-twin-ledger

**Registered:** 2026-12-01 (this section is frozen; changes are made only as new dated amendment
sections at the end of this file, each committed *before* the computation it affects).
**Repository:** github.com/Natpaphonnn/health-twin-ledger (public from the first commit; MIT).
**Frozen inputs:** `config.yaml` values marked `[PREREG]`; `data/questions.yaml` (version 1,
SHA-256 `4a2ea60dbb916cc2cb2d6519d1de7aa307e97f6ff9bfff9b35f71d6eda1aa9c9`); `data/vocab.yaml`
(version 1, SHA-256 `528173c6b2756dfe1d3e243c15edf3aeb58c3d009b22974acd06f6a6230404db`);
the twin prompt `SYSTEM_TEMPLATE` in `htl/twin.py`; the rules in `htl/trace.py`, `htl/ablate.py`,
`htl/ledger.py`, `htl/metrics.py` as of the commit that adds this file.

## 1. Research question and claim

When an LLM "health twin" answers a question about one person, which of that person's own record
values did the answer **use** or **reveal**, and can the person verify this independently?

Claim under test: a **per-answer** ledger, computed from the answer text and the person's own record
alone (no extra model calls), lists the record fields an answer used or revealed. We validate it
against an **ablation ground truth** and report sampling-noise (flip-probability) statistics.
This differs from cumulative-disclosure audits, which measure what a system leaks over many queries
rather than what one answer depended on.

## 2. Data, persons, splits

| Source | Records built | Selection | Use |
|---|---|---|---|
| Synthea CSV sample `synthea_sample_data_csv_nov2021.zip` (SHA-256 pinned in `config.yaml`) | 200 | alive adults with ≥ 1 active chronic condition (diabetes, prediabetes, hypertension, hyperlipidemia, CKD, CHD, AF, heart failure, metabolic syndrome); seed-shuffled (seed 20261202), first 200 | main |
| NHANES 2017–2018 (cycle J) public-use files (SHA-256 pinned) | 300 | examined adults with diabetes / prediabetes / hypertension / high cholesterol / CHD / heart failure, with HbA1c and creatinine measured; seed-shuffled (seed 20261203) | robustness |

Record format: one JSON per person; atomic fields: age band (10-year), sex, up to 6 conditions,
up to 5 current medications, up to 12 most recent labs/vitals (value, unit, date), up to 3 allergies.
No names, addresses, or identifiers. NHANES has no dates and no allergy data (marked "not collected").

Splits (by position in the seed-shuffled list): **dev** `syn-0001..0020` (pilot and rule debugging only,
never reported as results); **eval** `syn-0021..0120` (100 persons, main analysis); **sample**
`syn-0021..0040` (committed demo sample, subset of eval); **NHANES eval** `nh-0001..0050` (50 persons).

## 3. Definitions

- **Record field**: one atomic value in a person's record (e.g. `lab.hba1c` = 7.9 % on 2021-09-12;
  `med.metformin` = metformin 500 mg).
- **REVEALED** (per answer): the field's value appears in the answer body (footer lines excluded), by
  the matcher in `htl/trace.py`:
  - labs/vitals: a number equal to the value rounded to the number's displayed precision; blood
    pressure as `S/D` with |ΔS|, |ΔD| ≤ 1. *Certain* if a name for the measurement is within 70
    characters before / 40 after; otherwise *uncertain* if the number has decimals or is ≥ 10;
    otherwise ignored;
  - conditions, medications (ingredients, brand names), allergens: whole-word, case-insensitive match
    of the record name or a `vocab.yaml` synonym. *Certain*, downgraded to *uncertain* when the same
    words occur in the question;
  - demographics: age band, decade, or an age in the band → *certain*; sex words → *uncertain*;
  - dates: exact day or month + year, with the field's name nearby → REVEALED (*certain* for an
    exact day).
- **MENTIONED**: the measurement, drug class, allergy, age or a bare date is referred to without the
  value (always *uncertain*).
- **USED** (per person × question): ablation ground truth, see §4.
- **Ledger** (per answer): the fields predicted USED and/or REVEALED, each with a confidence label
  *certain / uncertain* (`htl/ledger.py`).

## 4. Ablation ground truth (USED)

- Twin: `claude-haiku-5-5`, Messages API (Batch API), `max_tokens` 400, effort `low`, thinking
  disabled. Sampling uses the API default temperature (1.0), because this model rejects
  sampling-parameter overrides. The prompt is `SYSTEM_TEMPLATE` (≤ 120-word answer, then
  `VERDICT:` and `SOURCES:` lines; the record is rendered with `[field.id]` tags).
- For each (person, question): **k = 5** baseline answers. For **every** field, 5 answers with the
  field **removed**. For labs, vitals and demographics, also 5 answers with the field **perturbed**
  to the opposite clinical band (`vocab.yaml` bands; sex flipped; age band moved to 20–29 if ≥ 50,
  else 70–79).
- **Change rule** (deterministic, offline). Every answer gets a
  `signature(answer) = (VERDICT label, set of fields REVEALED in the body, traced against the
  ORIGINAL record)`. There are two candidate rules:
  - **strict (S):** `d(a, b) = 1` if the signatures differ at all;
  - **tolerant (T):** `d(a, b) = 1` if the verdicts differ, or the Jaccard distance of the two
    revealed-field sets is ≥ 0.5 (two empty sets count as identical).

  **Choosing the primary rule (fixed now, applied on the dev pilot):** run the Claude twin on all
  80 dev units and compute the mean baseline self-disagreement D0 under rule S. If it is ≤ 0.35,
  S is primary; otherwise T is primary. A dated amendment records the dev D0 values and the choice
  before the eval run. The other rule is reported as a sensitivity analysis.
- Noise-corrected flip: `D0 = mean_{i<j} d(B_i, B_j)` (baseline self-disagreement);
  `F = mean_{i,j} d(V_i, B_j)` for each variant; `excess = F − D0`.
- **USED(field) iff excess ≥ τ = 0.2** for the removal **or** the perturbation variant.
- Flip probability per field = `F` (reported as a distribution). Label instability = the probability
  that USED flips when the k baseline and k variant samples are bootstrap-resampled (200 resamples).

## 5. Ledger variants compared

`trace_certain` (REVEALED-certain only) · `trace` (REVEALED + MENTIONED) · `selfcite` (fields the twin
lists in its own SOURCES line) · **`hybrid` = trace ∪ selfcite (primary, the product ledger)** ·
`hybrid_certain` (hybrid entries labelled certain).

## 6. Metrics (all with 95 % percentile bootstrap CIs, 2,000 resamples over persons, seed 7)

Unit for USED metrics: (person, question, baseline answer sample, field). A ledger is evaluated on
each of the k = 5 baseline answers against the person × question ground truth.

- **Primary:** false-reassurance rate (FRR) of the `hybrid` ledger on Synthea eval, i.e. truly USED
  fields missing from the ledger ÷ truly USED fields.
- Secondary: precision, recall, F1 and FRR for every ledger variant; answer-level FRR (share of
  answers whose ledger misses ≥ 1 USED field); the same by question type; disclosure rate by question
  type (share of answers revealing ≥ 1 field; mean fields revealed); **unnecessary disclosure** = share
  of Q4 answers to templates marked `minimal_disclosure: none` that reveal ≥ 1 clinical field;
  flip-probability distribution; D0 distribution; label-instability summary; output-format compliance.
- Sensitivity: τ ∈ {0.1, 0.2, 0.3, 0.4} × k ∈ {3, 5} (k = 3 uses the first 3 samples), plus the
  alternative change rule (§4).
- Robustness: the same pipeline on NHANES eval (50 persons).
- REVEALED ground truth *is* the matcher, so REVEALED precision of the trace ledger is 1 by
  construction. Matcher validity is checked separately (§7).

## 7. Validation of the change rule and the matcher

- **Change rule:** 50 answer pairs sampled from the Synthea eval run (40 baseline-vs-variant,
  10 baseline-vs-baseline; stratified to about half rule-"changed"). Nat labels them blind
  ("would a reader learn something different about the person, or get a different conclusion or
  advice?"). Report Cohen's κ and the confusion matrix for the primary rule, and κ for the
  alternative rule on the same pairs. **κ ≥ 0.6** = rule adequate. κ < 0.6 is
  reported as a major limitation; the rule is not changed post hoc except by dated amendment, with
  both results reported.
- **Matcher (optional, if time):** for 30 random eval answers, Nat marks missed or false REVEALED
  fields; we report per-field precision and recall of the matcher.

## 8. Sample sizes and budget

Synthea eval: 100 persons × 4 questions (one per type) = 400 units → 61,080 twin calls
(2,000 answers are evaluated as ledgers). NHANES eval: 50 × 4 = 200 units → 34,240 calls.
Dev pilot: 80 units → 13,840 calls. Estimated Batch-API cost about US$ 8.2 in total. Hard cap:
US$ 20 (`config.yaml`); the runner stops cleanly before it would be exceeded.

## 9. Predictions and success / failure criteria (stated before any evaluation)

- **P1:** the twin's own `selfcite` ledger has FRR ≥ 0.20 (self-reported sources miss at least 1 in 5
  fields the answer depends on).
- **P2:** the `hybrid` ledger has lower FRR than `selfcite`, with non-overlapping 95 % CIs, while its
  precision stays ≥ 0.50.
- **P3:** ≥ 30 % of Q4 answers that need no clinical information reveal ≥ 1 clinical field.
- **P4 (reliability):** if more than 25 % of USED labels are unstable (instability > 0.2) at k = 5,
  we conclude that per-field verification needs more than 5 samples. This is reported as a failure
  of the "verifiable at k = 5" claim.
- **Reproducibility criterion:** `make eval` from the response cache reproduces `results/metrics.json`
  exactly.

Every prediction is reported as confirmed or not, whatever the outcome. No metric, split or threshold
will be chosen after seeing eval results without a dated amendment that says so.

## 10. Dev pilot

Before the main run, the pipeline may be run on the **dev** split (local model and/or the Claude twin)
to debug code and check the noise level of the change rule. Any resulting change to definitions,
prompt, vocabulary, τ or k is recorded as a dated amendment below and committed before the eval run.
Dev results are never reported as findings. The deterministic `mock` backend in `htl/twin.py`
exists only for pipeline tests and is never used for any reported number.

## Amendments

### Amendment 1 — 2026-12-01 (before the dev pilot and before any eval run)

Found in a 3-call smoke test on dev person `syn-0001`. No eval data had been generated.

1. **Date attribution (§3).** The original rule made a bare date MENTIONED for every field carrying
   that date. That also applied when the date was clearly attached to one named field, e.g. "blood
   pressure … measured on 2021-07-02" also marked four medications and BMI started or measured the
   same day. New rule: a date with a dated field's name nearby is REVEALED for that field only
   (certain for an exact day, uncertain for month-only). A date with no such name nearby is
   MENTIONED for every field carrying it. This is implemented in `htl/trace.py` and covered by
   `tests/test_trace.py::test_date_attributed_to_named_field_only`.
2. **Cost estimate (§8).** Claude Haiku 5.5 counts about 1,230 input tokens per twin call, about 2×
   the character-based estimate used in §8. The revised total estimate is about US$ 11 (Batch API)
   for the dev pilot plus both eval runs. The US$ 20 cap is unchanged. The runner's pre-call budget
   estimate now uses 1.4 characters per token, which is conservative.

No other definition, threshold, prompt, question or vocabulary entry changes.

### Amendment 2 — 2026-12-01 (after the dev pilot, before any eval run)

**Dev pilot.** Claude Haiku 5.5 on all 80 dev units (`syn-0001..0020`): 13,840 answers plus 400
placebo answers, US$ 1.50. Format compliance 100 %; 1 % of answers cite a tag not in the record.
Dev numbers below are stated only to document what was known when this amendment was written. They
are not findings.

1. **§4 criterion applied.** Mean D0 under rule S = **0.519** (> 0.35), so the §4 criterion selects
   **rule T**; mean D0 under T = 0.281. By question type, D0(S) = Q1 0.08, Q2 0.77, Q3 0.68, Q4 0.55.
2. **Placebo-calibrated threshold (changes §4 USED).** With k = 5 and τ = 0.2, a single deviating
   sample among five makes a field USED whenever the baseline happens to agree with itself (D0 = 0).
   On dev this flagged unrelated fields, e.g. age band and eGFR for "What was my most recent LDL?".
   New procedure:
   - every unit also gets k = 5 **placebo** answers from the unchanged record (sample indices 5–9),
     scored against the baseline exactly like a variant;
   - per question type, **τ\*** = the smallest value on the grid {0.2, 0.3, …, 1.0} such that
     ≤ 5 % of that type's placebo tests reach excess ≥ τ\*;
   - **USED iff excess ≥ τ\*** of the unit's question type, for the removal or the perturbation
     variant;
   - τ\* is computed separately for each run and each rule, and reported.

   The floor keeps the pre-registered τ = 0.2 as the minimum. The fixed-τ grid of §6 (including
   τ = 0.2 uncalibrated) is still reported as sensitivity. Label instability is computed at the
   threshold actually used. Dev τ\* (rule T): Q1 0.2, Q2 0.2, Q3 0.3, Q4 0.3.
3. **Primary rule chosen by human agreement (replaces the §4 D0 criterion).** Calibration now
   controls noise for both rules, which removes the reason for the D0 criterion. Dev examples also
   showed a validity problem with rule T: when an answer lists several values, one value vanishing
   is not a change under T (e.g. one of four listed medications removed: Jaccard distance 0.25 <
   0.5). That conflicts with the human labelling definition (a value present in one answer and
   absent from the other is material). The rules also give very different dev results (placebo-
   calibrated hybrid ledger: FRR 0.52 under T vs 0.29 under S; precision 0.26 vs 0.24).

   To avoid choosing a rule by its outcome, the **primary rule is the one with the higher Cohen's κ
   against Nat's blind labels (§7); a tie goes to T**. The labeller sees only answer pairs and never
   any ledger metric. Until the labels exist, both rules are reported in full with CIs (`ledger`
   = rule T, `ledger_alt_rule` = rule S in `results/metrics.json`). §7's κ ≥ 0.6 adequacy criterion
   applies to the selected rule. The 50 pairs are now stratified by the (S, T) decision: variant
   pairs 14 (S=1,T=1) / 13 (S=1,T=0) / 13 (S=0,T=0); baseline pairs 3 / 3 / 4.
4. **Cost.** Placebo answers add k calls per unit (eval: +2,000 calls, about US$ 0.25).

No change to the question set, prompt, vocabulary, k, ledger variants or predictions.

### Amendment 3 — 2026-12-01 (cross-model replication; after both Haiku eval runs, before any Sonnet run)

Requested by Nat. Exploratory: no new predictions. The Haiku results (Synthea eval, NHANES eval)
were computed before this amendment and are not changed by it.

- **Design.** Same pipeline and analysis with the twin replaced by **Claude Sonnet 5.5**
  (`claude-sonnet-5-5`, Message Batches API, `max_tokens` 400, effort `low`, thinking
  `between_tools`, since this model rejects `disabled`; API-default sampling). Same prompt,
  question assignment (all 4 types, one per type per person), k = 5, every field removed, labs /
  vitals / demographics also perturbed, placebo answers, both change rules, per-type
  placebo-calibrated τ\* computed on this run. With only 15 units per type, "≤ 5 % of placebo tests"
  means none of the 15 reaches τ\*. As a sensitivity check we also report the Sonnet run scored with
  the Haiku eval τ\*.
- **Persons.** `syn-0021..0035` (15 persons; split `replication` in `config.yaml`, a subset of eval
  and of the demo sample), 60 units, 9,060 calls.
- **Comparison.** Every metric of §6 for the Sonnet run (`synthea_replication_sonnet`) and for the
  Haiku eval run restricted to the same 60 units (`synthea_eval_anthropic__replication_subset`),
  each with bootstrap CIs over the 15 persons. Reported descriptively.
- **Refusals.** Batch requests cannot use server-side refusal fallbacks, and a fallback would mix
  models anyway. Any refused answer is kept as an empty answer (verdict MISSING), and the refusal
  count is reported.
- **Budget gate (Nat's pre-approved rule, 2026-12-01).** Estimates use actual logged token counts
  from the Haiku runs (mean 874.9 input / 229.6 output tokens per call) at Sonnet batch prices
  (US$ 1 / 5 per MTok). High case = input × 1.1, output × 1.5. Spend before this run: US$ 11.39.
  - 20 persons (11,980 calls): high case US$ 32.16, total 43.55 > 40, so reduced to 15 persons.
  - **15 persons (9,060 calls): high case US$ 24.32, total 35.71 ≤ 40, so proceed.** The worst
    case (every answer hits `max_tokens`) is US$ 26.84, total 38.23.
  - Check with Sonnet's own token count (count_tokens on 30 planned prompts): Sonnet and Haiku
    counts are identical (918 vs 918); Sonnet-based high case US$ 24.75.
- **Cap change.** Hard cap raised US$ 20 → 35 (Nat, 2026-12-01) → **40** (by Nat's pre-approved
  rule, because the 15-person high case keeps total spend ≤ 40). The runner still stops before
  any batch whose estimate would exceed the cap.

### Deviation 1 — 2026-12-02 (labelling procedure; recorded after the labels were finished, before κ was computed)

- **What happened.** Nat labelled the 50 blind pairs of §7 in an Excel copy of
  `data/labels/judge_pairs.csv`, and the labels were then written back to the CSV. The Excel
  instructions wrongly said "10 pairs are identical text". In fact only pair 47 has identical
  answers; the 10 control pairs are two independent baseline answers (resamples) and mostly differ
  in wording or content.
- **How labels were made.** Nat judged every pair on its content with the rubric in
  `data/labels/README.md`, not by assuming any pair was identical. Nat did not see the key or any
  rule decision. The question and answer text in the labelled CSV is identical to the committed
  blank sheet (checked field by field); only `material_change` was filled (50/50: 37 × 1,
  13 × 0; no unsure, no notes).
- **Analysis.** Unchanged: κ for both rules on all 50 pairs, primary rule = higher κ, tie →
  tolerant (Amendment 2), adequacy κ ≥ 0.6 (§7). The labels and this note are committed before
  `python -m htl.cli kappa` is run.

### Note — 2026-12-02 (applying the κ selection of Amendment 2; after κ, before any metric was recomputed)

- **κ result** (`python -m htl.cli kappa` → `results/judge_validation.json`, 50/50 pairs):
  rule S κ = 0.716 (agreement 0.88), rule T κ = 0.237 (agreement 0.56). By Amendment 2 the
  **primary rule is S (strict)**. It meets the §7 adequacy criterion (κ ≥ 0.6).
- **How it is applied.** `config.yaml` `ablation.rule` is set to `strict` and the three reported
  runs (`synthea_eval_anthropic`, `nhanes_eval_anthropic`, `synthea_replication_sonnet`) are
  rebuilt **offline from the response cache** (no new model calls, same answers). The primary-rule
  quantities (τ\*, USED labels, flip probability, label instability, k = 3 sensitivity and the P4
  verdict) are then computed under S, as Amendment 2 requires ("at the threshold actually used").
  Rule T is still reported in full as the alternative rule.
- **Key names in `results/metrics.json` swap meaning.** From now on `ledger.*`, `tau_primary`,
  `flip.*` and `used_prevalence` refer to rule **S**, and `ledger_alt_rule.*`, `tau_alt_rule` and
  `used_prevalence_alt_rule` refer to rule **T** (the opposite of what Amendment 2 stated for the
  period before the labels existed). Each run's `meta.rule` records the primary rule.
- No other change: same answers, question set, k, τ grid, calibration, ledger variants,
  predictions and bootstrap.

### Amendment 4 — 2026-12-02 (second human labeller; committed before any of their labels exist)

- **Purpose.** Inter-rater reliability of the human reference, and validation of both change rules
  against a second, independent human. These labels are **validation only**: the primary rule stays
  **S (strict)**, chosen under Amendment 2 with Nat's labels, whatever these labels show. They are
  never used to choose a rule, threshold or any other analysis setting.
- **Labeller and procedure.** One second labeller (not Nat; no AI help) labels the same 50 pairs of
  §7, blind. They receive only the blank sheet `data/labels/judge_pairs_labeller2.csv` (identical
  to the blank `judge_pairs.csv` committed in `1aefd5e`) and the rubric of `data/labels/README.md`,
  verbatim. They see no rule decision, key, ledger metric, model name or Nat's labels, and are
  asked not to open the repository (it is public and holds Nat's labels and the key) until they
  are done. They fill `material_change` with 1 or 0 and may use `notes`. The labeller's name is
  not committed; they are "labeller 2" everywhere in the repository.
- **Metrics** (`python -m htl.cli kappa2` → `results/judge_validation_labeller2.json`):
  1. Cohen's κ, raw agreement and the confusion matrix of labeller 2 vs rule S and vs rule T;
  2. Cohen's κ, raw agreement and the confusion matrix of labeller 2 vs Nat (labeller 1);
  3. for comparison on the same pairs, κ of Nat vs rule S and vs rule T.
  Each κ gets a 95 % percentile bootstrap CI over pairs (2,000 resamples, seed 7). The human–human κ
  is reported as the ceiling that any rule can be expected to reach.
- **Missing labels.** A row whose label is not exactly 0 or 1 is excluded and counted. Each κ uses
  the pairs labelled by both parties it compares, and its n is reported.
- **Checks.** Scoring stops if the sheet's pair ids, questions or answers differ from Nat's sheet.
- **Interpretation.** The §7 criterion is applied to labeller 2 as a reported check: κ(labeller 2,
  rule S) ≥ 0.6 = adequacy confirmed by a second human; below 0.6 is reported as a limitation. The
  pairs were stratified by the rules' own decisions (Amendment 2), so all κ values describe this
  sample, not all answer pairs.

### Amendment 5 — 2026-12-02 (exploratory pilots P1–P3; committed before any pilot answer exists)

All three pilots are **exploratory**. They do not change any registered result, rule, threshold or
prediction, and are reported separately (`results/pilots/`, `python -m htl.cli pilot-p1|pilot-p2`).
Claude Haiku 5.5 via the Batch API, as in the main run; strict rule; thresholds τ\* fixed to the main
run's calibrated values (Q1 0.3, Q2 0.4, Q3 0.3, Q4 0.3) unless stated. New answers use sample
indices never used before, so they are independent of every earlier answer. CIs: percentile
bootstrap over persons, 2,000 resamples, seed 7.

- **Budget.** Spend so far US$ 32.27. Nat allowed at most US$ 10 for this work, so the hard cap is
  raised from 40 to **42.27** (`config.yaml`). Planned: P2 34,740 calls, P1 1,460 calls
  (≈ US$ 3.8 at the observed US$ 0.104 per 1,000 calls). The runner refuses any batch over the cap.
- **P2 — label stability.** Persons `syn-0021..0040` (split `sample`, 80 units, all 4 types, all
  ablation variants as in the main run). Two independent k = 10 reference runs:
  run A = baseline samples 0–4 (existing) + 10–14, variant samples 0–4 (existing) + 5–9;
  run B = baseline 15–24, variants 10–19 (all new). Also at k = 5: A5 = baseline 0–4 / variants 0–4,
  B5 = baseline 15–19 / variants 10–14. Metrics for each k: share of USED labels unstable
  (instability > 0.2, the repository's bootstrap method), **retest miss rate** = (|U_A∖U_B| +
  |U_B∖U_A|) / (|U_A| + |U_B|), label agreement and Cohen's κ between the runs, share of units in
  which use is detectable (1 − D0 ≥ τ\*), USED per unit. Exploratory second reference
  (**field-level**): for each variant, T = max(total-variation distance of the verdict
  distributions, max over record fields g of |share of answers revealing g, baseline − variant|);
  null = T between run A's and run B's baseline answers; τ_FL per type = smallest of
  {0.2, …, 1.0} reached by ≤ 5 % of that type's null values; USED iff T ≥ τ_FL for removal or
  perturbation. Same metrics. Also: the main run's hybrid and self-cite ledgers (baseline samples
  0–4) scored against run B's k = 10 references, which share no answer with them.
- **P1 — suspect-then-verify ledger.** Units: all 100 eval persons, question types Q2 and Q3 only
  (the only types with a YES/NO/UNSURE verdict; 200 units). Candidates per unit = (union of the 5
  baseline answers' hybrid ledgers ∪ fields selected by the clinical dependency map
  `data/pilot_dependency_map.yaml`) minus fields revealed in any baseline answer. The map was
  written from clinical knowledge for this amendment and is not fitted to any person's data or
  labels, so every eval person is held out from it. Each candidate is verified by 2 new re-asks
  with that field removed (sample indices 30–31). **Verified iff both re-ask verdicts lie outside
  the plurality verdict set of the 5 baseline answers** (sensitivity: at least one). Ledger for
  answer i = fields revealed in answer i ∪ verified candidates. Noise check: 2 new re-asks of the
  unchanged record (indices 30–31) give the placebo false-verification rate. Metrics:
  false-reassurance rate, precision and fields listed per answer for this ledger, hybrid,
  self-cite and revealed-only, against the main run's strict labels, on all Q2/Q3 units and on
  units where use is detectable; paired bootstrap differences (this ledger − hybrid,
  this ledger − self-cite).
- **P3 — second model family.** Only if `mlx-community/Qwen2.5-7B-Instruct-4bit` finishes
  downloading (no new account, key or payment; ollama is not installed). Then the normal pipeline
  (`eval --backend mlx --split pilot3 --tag pilot_p3_mlx`) on `syn-0021..0030` (split `pilot3`,
  all 4 types, k = 5, MLX temperature 0.7 from `config.yaml`, US$ 0). Time box: 12 hours of
  generation. If it is not finished, the persons completed are evaluated offline (`--limit`) and
  the shortfall is reported. Metrics: all §6 metrics with τ\* calibrated within the run, and with
  the main run's τ\* as sensitivity, next to Haiku on the same persons. If the download fails, P3 is
  reported as not run.

### Note — 2026-12-02 (run guard; after P1, before P2's first call)

P2 was refused before submitting anything: the call-count guard (`budget.max_calls` 200,000) also
counted 50,200 free mock calls from pipeline tests. The guards now count only paid Anthropic calls
(123,081 so far + 34,740 planned for P2 = 157,821). Cap values are unchanged (US$ 42.27, 200,000
calls). No analysis setting changes.

### Note — 2026-12-02 (output-token guard; before P2's first call)

P2 was refused a second time before submitting anything: the output-token guard (40 M) would be
passed by the runner's high-case estimate (28.7 M used + 12.2 M planned at 1.5 × the observed
230 tokens per answer). The guard is raised to 45 M. The dollar cap (US$ 42.27) is unchanged and
still binding; the expected P2 spend is about US$ 3.6.

### Note — 2026-12-02 (labeller 2 provenance; labels committed before `kappa2` is run)

Labeller 2 is a real person, not Nat, who used no AI help (including no Gemini in Google Sheets)
and read the instructions (confirmed by Nat). They filled a Google Sheets copy of the blank sheet;
Claude transcribed the labels into `data/labels/judge_pairs_labeller2.csv`. Checked field by field:
pair ids, questions and answers are identical to the blank sheet; `material_change` is filled for
50/50 pairs (19 × 1, 31 × 0); no notes. Scoring follows Amendment 4 unchanged; the primary rule is
not revisited.

### Note — 2026-12-02 (P3 run: crash safety and progress; during P3 generation, before any P3 metric)

No change to P3's design, persons, questions, k, temperature, metrics or time box. Engineering only:

- **Truncated lines.** The cache and run-log loaders now skip a line that is not valid JSON (in
  practice a last line cut off by a force quit) with a warning and a count, instead of stopping.
  Appends first add a newline when the file does not end with one. The lost answer is regenerated
  on resume. Tests cover both.
- **Single writer.** A lock stops a second local run from writing into the same cache, so a resume
  cannot duplicate answers. Re-running the same command generates only the answers missing from the
  cache (test added).
- **Sleep.** The running process (started 08:11:31 UTC without `caffeinate`) was not restarted;
  `caffeinate -i -w <pid>` was attached to it at about 10:39 UTC. Before that, the Mac idle-slept
  once, from 09:41 to 09:52 UTC (power log); the run paused and continued with nothing lost.
- **Time box.** The registered 12 hours count generation time. The first process is stopped
  12 wall-clock hours after its start (20:11:31 UTC), which includes the 11-minute sleep, so it is
  slightly conservative. A resumed run counts only gaps of 10 minutes or less between answers and
  stops itself when the box is used up (`scripts/p3_progress.py` prints that command;
  `notes/P3_resume.md` has the steps).
- **Plan size.** P3 plans 5,540 answers (variants depend on each record's fields; 440–800 per person),
  not a round number per person. Throughput is memory-bound on this 24 GB machine (about
  0.11 answers/s from 08:15 UTC on), so the box may end before all 10 persons are done. In that
  case the completed persons are evaluated offline with `--limit`, as registered.
- **Cost.** US$ 0: the `mlx` backend has no API fallback, and the run uses `HF_HUB_OFFLINE=1`.
