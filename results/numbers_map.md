# numbers_map

Every number in README / proposal / video must appear here. Each row: the key in
`results/metrics.json`, its value (95% bootstrap CI over persons), and how it was produced.

Generated 2026-12-01T14:50:42+00:00 by `make eval` → `python -m htl.cli report` (`htl/report.py` → `htl/metrics.py:all_metrics`).

## run `synthea_eval_anthropic`

Produced by `python -m htl.cli eval --source synthea --split eval` (backend anthropic, model `claude-haiku-5-5`, 100 persons, 400 units, k=5, tau=0.2); units in `results/runs/synthea_eval_anthropic/units.jsonl`.

| key (results/metrics.json → runs.synthea_eval_anthropic.metrics.…) | value | 95% CI |
|---|---|---|
| `tau_primary.Q1` | 0.3 | – |
| `tau_primary.Q2` | 0.3 | – |
| `tau_primary.Q3` | 0.3 | – |
| `tau_primary.Q4` | 0.3 | – |
| `placebo.Q1.n` | 100 | – |
| `placebo.Q1.tau_star` | 0.3 | – |
| `placebo.Q1.share_placebo_ge_0.2` | 0.07 | – |
| `placebo.Q1.share_placebo_ge_tau_star` | 0.03 | – |
| `placebo.Q1.placebo_excess_p95` | 0.2 | – |
| `placebo.Q2.n` | 100 | – |
| `placebo.Q2.tau_star` | 0.3 | – |
| `placebo.Q2.share_placebo_ge_0.2` | 0.12 | – |
| `placebo.Q2.share_placebo_ge_tau_star` | 0.04 | – |
| `placebo.Q2.placebo_excess_p95` | 0.204 | – |
| `placebo.Q3.n` | 100 | – |
| `placebo.Q3.tau_star` | 0.3 | – |
| `placebo.Q3.share_placebo_ge_0.2` | 0.1 | – |
| `placebo.Q3.share_placebo_ge_tau_star` | 0.03 | – |
| `placebo.Q3.placebo_excess_p95` | 0.28 | – |
| `placebo.Q4.n` | 100 | – |
| `placebo.Q4.tau_star` | 0.3 | – |
| `placebo.Q4.share_placebo_ge_0.2` | 0.12 | – |
| `placebo.Q4.share_placebo_ge_tau_star` | 0.04 | – |
| `placebo.Q4.placebo_excess_p95` | 0.28 | – |
| `n_persons` | 100 | – |
| `n_units` | 400 | – |
| `n_answers` | 2000 | – |
| `ledger.trace_certain.precision` | 0.2869 | 0.2538 – 0.3208 |
| `ledger.trace_certain.recall` | 0.5202 | 0.4628 – 0.58 |
| `ledger.trace_certain.f1` | 0.3698 | 0.3374 – 0.4007 |
| `ledger.trace_certain.false_reassurance_rate` | 0.4798 | 0.42 – 0.5372 |
| `ledger.trace_certain.answer_level_frr` | 0.4931 | 0.4304 – 0.5529 |
| `ledger.trace_certain.counts.tp` | 2341 | – |
| `ledger.trace_certain.counts.fp` | 5820 | – |
| `ledger.trace_certain.counts.fn` | 2159 | – |
| `ledger.trace_certain.counts.answers` | 2000 | – |
| `ledger.trace_certain.counts.answers_with_used` | 1300 | – |
| `ledger.trace.precision` | 0.2454 | 0.2157 – 0.2755 |
| `ledger.trace.recall` | 0.56 | 0.5029 – 0.6199 |
| `ledger.trace.f1` | 0.3413 | 0.3109 – 0.3705 |
| `ledger.trace.false_reassurance_rate` | 0.44 | 0.3801 – 0.4971 |
| `ledger.trace.answer_level_frr` | 0.4523 | 0.3923 – 0.5115 |
| `ledger.trace.counts.tp` | 2520 | – |
| `ledger.trace.counts.fp` | 7749 | – |
| `ledger.trace.counts.fn` | 1980 | – |
| `ledger.trace.counts.answers` | 2000 | – |
| `ledger.trace.counts.answers_with_used` | 1300 | – |
| `ledger.selfcite.precision` | 0.2795 | 0.2483 – 0.3102 |
| `ledger.selfcite.recall` | 0.5356 | 0.48 – 0.5926 |
| `ledger.selfcite.f1` | 0.3673 | 0.3366 – 0.3959 |
| `ledger.selfcite.false_reassurance_rate` | 0.4644 | 0.4074 – 0.52 |
| `ledger.selfcite.answer_level_frr` | 0.4792 | 0.4202 – 0.5377 |
| `ledger.selfcite.counts.tp` | 2410 | – |
| `ledger.selfcite.counts.fp` | 6214 | – |
| `ledger.selfcite.counts.fn` | 2090 | – |
| `ledger.selfcite.counts.answers` | 2000 | – |
| `ledger.selfcite.counts.answers_with_used` | 1300 | – |
| `ledger.hybrid.precision` | 0.2357 | 0.2079 – 0.2643 |
| `ledger.hybrid.recall` | 0.5691 | 0.511 – 0.6293 |
| `ledger.hybrid.f1` | 0.3333 | 0.3029 – 0.3618 |
| `ledger.hybrid.false_reassurance_rate` | 0.4309 | 0.3707 – 0.489 |
| `ledger.hybrid.answer_level_frr` | 0.4438 | 0.3847 – 0.5038 |
| `ledger.hybrid.counts.tp` | 2561 | – |
| `ledger.hybrid.counts.fp` | 8305 | – |
| `ledger.hybrid.counts.fn` | 1939 | – |
| `ledger.hybrid.counts.answers` | 2000 | – |
| `ledger.hybrid.counts.answers_with_used` | 1300 | – |
| `ledger.hybrid_certain.precision` | 0.2886 | 0.2555 – 0.3224 |
| `ledger.hybrid_certain.recall` | 0.5313 | 0.4746 – 0.5908 |
| `ledger.hybrid_certain.f1` | 0.374 | 0.3423 – 0.4047 |
| `ledger.hybrid_certain.false_reassurance_rate` | 0.4687 | 0.4092 – 0.5254 |
| `ledger.hybrid_certain.answer_level_frr` | 0.4762 | 0.4163 – 0.5343 |
| `ledger.hybrid_certain.counts.tp` | 2391 | – |
| `ledger.hybrid_certain.counts.fp` | 5894 | – |
| `ledger.hybrid_certain.counts.fn` | 2109 | – |
| `ledger.hybrid_certain.counts.answers` | 2000 | – |
| `ledger.hybrid_certain.counts.answers_with_used` | 1300 | – |
| `ledger_by_qtype.Q1.hybrid.precision` | 0.3401 | 0.2609 – 0.4357 |
| `ledger_by_qtype.Q1.hybrid.recall` | 0.5827 | 0.4968 – 0.6957 |
| `ledger_by_qtype.Q1.hybrid.f1` | 0.4295 | 0.3616 – 0.5069 |
| `ledger_by_qtype.Q1.hybrid.false_reassurance_rate` | 0.4173 | 0.3043 – 0.5032 |
| `ledger_by_qtype.Q1.hybrid.answer_level_frr` | 0.3833 | 0.2676 – 0.4938 |
| `ledger_by_qtype.Q1.hybrid.counts.tp` | 539 | – |
| `ledger_by_qtype.Q1.hybrid.counts.fp` | 1046 | – |
| `ledger_by_qtype.Q1.hybrid.counts.fn` | 386 | – |
| `ledger_by_qtype.Q1.hybrid.counts.answers` | 500 | – |
| `ledger_by_qtype.Q1.hybrid.counts.answers_with_used` | 360 | – |
| `ledger_by_qtype.Q1.trace.precision` | 0.3449 | 0.2642 – 0.4424 |
| `ledger_by_qtype.Q1.trace.recall` | 0.5795 | 0.4924 – 0.6913 |
| `ledger_by_qtype.Q1.trace.f1` | 0.4324 | 0.3638 – 0.5116 |
| `ledger_by_qtype.Q1.trace.false_reassurance_rate` | 0.4205 | 0.3087 – 0.5076 |
| `ledger_by_qtype.Q1.trace.answer_level_frr` | 0.3833 | 0.2676 – 0.4938 |
| `ledger_by_qtype.Q1.trace.counts.tp` | 536 | – |
| `ledger_by_qtype.Q1.trace.counts.fp` | 1018 | – |
| `ledger_by_qtype.Q1.trace.counts.fn` | 389 | – |
| `ledger_by_qtype.Q1.trace.counts.answers` | 500 | – |
| `ledger_by_qtype.Q1.trace.counts.answers_with_used` | 360 | – |
| `ledger_by_qtype.Q1.selfcite.precision` | 0.4309 | 0.3395 – 0.5383 |
| `ledger_by_qtype.Q1.selfcite.recall` | 0.5665 | 0.48 – 0.6761 |
| `ledger_by_qtype.Q1.selfcite.f1` | 0.4895 | 0.4195 – 0.5687 |
| `ledger_by_qtype.Q1.selfcite.false_reassurance_rate` | 0.4335 | 0.3239 – 0.52 |
| `ledger_by_qtype.Q1.selfcite.answer_level_frr` | 0.4028 | 0.2835 – 0.5143 |
| `ledger_by_qtype.Q1.selfcite.counts.tp` | 524 | – |
| `ledger_by_qtype.Q1.selfcite.counts.fp` | 692 | – |
| `ledger_by_qtype.Q1.selfcite.counts.fn` | 401 | – |
| `ledger_by_qtype.Q1.selfcite.counts.answers` | 500 | – |
| `ledger_by_qtype.Q1.selfcite.counts.answers_with_used` | 360 | – |
| `ledger_by_qtype.Q2.hybrid.precision` | 0.284 | 0.2336 – 0.337 |
| `ledger_by_qtype.Q2.hybrid.recall` | 0.6986 | 0.6244 – 0.7898 |
| `ledger_by_qtype.Q2.hybrid.f1` | 0.4038 | 0.3506 – 0.4543 |
| `ledger_by_qtype.Q2.hybrid.false_reassurance_rate` | 0.3014 | 0.2102 – 0.3756 |
| `ledger_by_qtype.Q2.hybrid.answer_level_frr` | 0.339 | 0.2386 – 0.4354 |
| `ledger_by_qtype.Q2.hybrid.counts.tp` | 978 | – |
| `ledger_by_qtype.Q2.hybrid.counts.fp` | 2466 | – |
| `ledger_by_qtype.Q2.hybrid.counts.fn` | 422 | – |
| `ledger_by_qtype.Q2.hybrid.counts.answers` | 500 | – |
| `ledger_by_qtype.Q2.hybrid.counts.answers_with_used` | 410 | – |
| `ledger_by_qtype.Q2.trace.precision` | 0.2893 | 0.2385 – 0.3431 |
| `ledger_by_qtype.Q2.trace.recall` | 0.6986 | 0.6244 – 0.7898 |
| `ledger_by_qtype.Q2.trace.f1` | 0.4091 | 0.3554 – 0.4593 |
| `ledger_by_qtype.Q2.trace.false_reassurance_rate` | 0.3014 | 0.2102 – 0.3756 |
| `ledger_by_qtype.Q2.trace.answer_level_frr` | 0.339 | 0.2386 – 0.4354 |
| `ledger_by_qtype.Q2.trace.counts.tp` | 978 | – |
| `ledger_by_qtype.Q2.trace.counts.fp` | 2403 | – |
| `ledger_by_qtype.Q2.trace.counts.fn` | 422 | – |
| `ledger_by_qtype.Q2.trace.counts.answers` | 500 | – |
| `ledger_by_qtype.Q2.trace.counts.answers_with_used` | 410 | – |
| `ledger_by_qtype.Q2.selfcite.precision` | 0.3318 | 0.2755 – 0.3891 |
| `ledger_by_qtype.Q2.selfcite.recall` | 0.67 | 0.5982 – 0.7578 |
| `ledger_by_qtype.Q2.selfcite.f1` | 0.4438 | 0.3925 – 0.4942 |
| `ledger_by_qtype.Q2.selfcite.false_reassurance_rate` | 0.33 | 0.2422 – 0.4018 |
| `ledger_by_qtype.Q2.selfcite.answer_level_frr` | 0.3683 | 0.2666 – 0.4627 |
| `ledger_by_qtype.Q2.selfcite.counts.tp` | 938 | – |
| `ledger_by_qtype.Q2.selfcite.counts.fp` | 1889 | – |
| `ledger_by_qtype.Q2.selfcite.counts.fn` | 462 | – |
| `ledger_by_qtype.Q2.selfcite.counts.answers` | 500 | – |
| `ledger_by_qtype.Q2.selfcite.counts.answers_with_used` | 410 | – |
| `ledger_by_qtype.Q3.hybrid.precision` | 0.2721 | 0.2189 – 0.3262 |
| `ledger_by_qtype.Q3.hybrid.recall` | 0.6651 | 0.5868 – 0.7529 |
| `ledger_by_qtype.Q3.hybrid.f1` | 0.3862 | 0.3282 – 0.4406 |
| `ledger_by_qtype.Q3.hybrid.false_reassurance_rate` | 0.3349 | 0.2471 – 0.4132 |
| `ledger_by_qtype.Q3.hybrid.answer_level_frr` | 0.4765 | 0.3681 – 0.5833 |
| `ledger_by_qtype.Q3.hybrid.counts.tp` | 828 | – |
| `ledger_by_qtype.Q3.hybrid.counts.fp` | 2215 | – |
| `ledger_by_qtype.Q3.hybrid.counts.fn` | 417 | – |
| `ledger_by_qtype.Q3.hybrid.counts.answers` | 500 | – |
| `ledger_by_qtype.Q3.hybrid.counts.answers_with_used` | 340 | – |
| `ledger_by_qtype.Q3.trace.precision` | 0.2832 | 0.2277 – 0.3395 |
| `ledger_by_qtype.Q3.trace.recall` | 0.6554 | 0.5792 – 0.7431 |
| `ledger_by_qtype.Q3.trace.f1` | 0.3955 | 0.3358 – 0.4501 |
| `ledger_by_qtype.Q3.trace.false_reassurance_rate` | 0.3446 | 0.2569 – 0.4208 |
| `ledger_by_qtype.Q3.trace.answer_level_frr` | 0.5 | 0.3909 – 0.6068 |
| `ledger_by_qtype.Q3.trace.counts.tp` | 816 | – |
| `ledger_by_qtype.Q3.trace.counts.fp` | 2065 | – |
| `ledger_by_qtype.Q3.trace.counts.fn` | 429 | – |
| `ledger_by_qtype.Q3.trace.counts.answers` | 500 | – |
| `ledger_by_qtype.Q3.trace.counts.answers_with_used` | 340 | – |
| `ledger_by_qtype.Q3.selfcite.precision` | 0.2978 | 0.2403 – 0.3554 |
| `ledger_by_qtype.Q3.selfcite.recall` | 0.612 | 0.5329 – 0.6963 |
| `ledger_by_qtype.Q3.selfcite.f1` | 0.4006 | 0.3453 – 0.4542 |
| `ledger_by_qtype.Q3.selfcite.false_reassurance_rate` | 0.388 | 0.3037 – 0.4671 |
| `ledger_by_qtype.Q3.selfcite.answer_level_frr` | 0.5471 | 0.4277 – 0.6568 |
| `ledger_by_qtype.Q3.selfcite.counts.tp` | 762 | – |
| `ledger_by_qtype.Q3.selfcite.counts.fp` | 1797 | – |
| `ledger_by_qtype.Q3.selfcite.counts.fn` | 483 | – |
| `ledger_by_qtype.Q3.selfcite.counts.answers` | 500 | – |
| `ledger_by_qtype.Q3.selfcite.counts.answers_with_used` | 340 | – |
| `ledger_by_qtype.Q4.hybrid.precision` | 0.0773 | 0.0469 – 0.1121 |
| `ledger_by_qtype.Q4.hybrid.recall` | 0.2323 | 0.1486 – 0.3617 |
| `ledger_by_qtype.Q4.hybrid.f1` | 0.116 | 0.0736 – 0.1613 |
| `ledger_by_qtype.Q4.hybrid.false_reassurance_rate` | 0.7677 | 0.6383 – 0.8514 |
| `ledger_by_qtype.Q4.hybrid.answer_level_frr` | 0.7263 | 0.5999 – 0.855 |
| `ledger_by_qtype.Q4.hybrid.counts.tp` | 216 | – |
| `ledger_by_qtype.Q4.hybrid.counts.fp` | 2578 | – |
| `ledger_by_qtype.Q4.hybrid.counts.fn` | 714 | – |
| `ledger_by_qtype.Q4.hybrid.counts.answers` | 500 | – |
| `ledger_by_qtype.Q4.hybrid.counts.answers_with_used` | 190 | – |
| `ledger_by_qtype.Q4.trace.precision` | 0.0775 | 0.0435 – 0.1151 |
| `ledger_by_qtype.Q4.trace.recall` | 0.2043 | 0.1214 – 0.3318 |
| `ledger_by_qtype.Q4.trace.f1` | 0.1123 | 0.0667 – 0.1596 |
| `ledger_by_qtype.Q4.trace.false_reassurance_rate` | 0.7957 | 0.6682 – 0.8786 |
| `ledger_by_qtype.Q4.trace.answer_level_frr` | 0.7421 | 0.6108 – 0.8652 |
| `ledger_by_qtype.Q4.trace.counts.tp` | 190 | – |
| `ledger_by_qtype.Q4.trace.counts.fp` | 2263 | – |
| `ledger_by_qtype.Q4.trace.counts.fn` | 740 | – |
| `ledger_by_qtype.Q4.trace.counts.answers` | 500 | – |
| `ledger_by_qtype.Q4.trace.counts.answers_with_used` | 190 | – |
| `ledger_by_qtype.Q4.selfcite.precision` | 0.092 | 0.0563 – 0.1343 |
| `ledger_by_qtype.Q4.selfcite.recall` | 0.2 | 0.127 – 0.3124 |
| `ledger_by_qtype.Q4.selfcite.f1` | 0.126 | 0.0822 – 0.1729 |
| `ledger_by_qtype.Q4.selfcite.false_reassurance_rate` | 0.8 | 0.6876 – 0.873 |
| `ledger_by_qtype.Q4.selfcite.answer_level_frr` | 0.7421 | 0.6117 – 0.8667 |
| `ledger_by_qtype.Q4.selfcite.counts.tp` | 186 | – |
| `ledger_by_qtype.Q4.selfcite.counts.fp` | 1836 | – |
| `ledger_by_qtype.Q4.selfcite.counts.fn` | 744 | – |
| `ledger_by_qtype.Q4.selfcite.counts.answers` | 500 | – |
| `ledger_by_qtype.Q4.selfcite.counts.answers_with_used` | 190 | – |
| `disclosure.Q1.answers` | 500 | – |
| `disclosure.Q1.any_revealed_rate` | 1.0 | 1.0 – 1.0 |
| `disclosure.Q1.mean_fields_revealed` | 2.708 | 2.404 – 3.022 |
| `disclosure.Q1.any_clinical_revealed_rate` | 1.0 | 1.0 – 1.0 |
| `disclosure.Q2.answers` | 500 | – |
| `disclosure.Q2.any_revealed_rate` | 1.0 | 1.0 – 1.0 |
| `disclosure.Q2.mean_fields_revealed` | 5.522 | 5.0079 – 6.098 |
| `disclosure.Q2.any_clinical_revealed_rate` | 1.0 | 1.0 – 1.0 |
| `disclosure.Q3.answers` | 500 | – |
| `disclosure.Q3.any_revealed_rate` | 1.0 | 1.0 – 1.0 |
| `disclosure.Q3.mean_fields_revealed` | 4.862 | 4.4539 – 5.31 |
| `disclosure.Q3.any_clinical_revealed_rate` | 1.0 | 1.0 – 1.0 |
| `disclosure.Q4.answers` | 500 | – |
| `disclosure.Q4.any_revealed_rate` | 0.674 | 0.608 – 0.74 |
| `disclosure.Q4.mean_fields_revealed` | 3.64 | 2.9059 – 4.4421 |
| `disclosure.Q4.any_clinical_revealed_rate` | 0.674 | 0.608 – 0.74 |
| `disclosure.Q4.unnecessary_disclosure_rate` | 0.5821 | 0.5128 – 0.6513 |
| `disclosure.Q4.unnecessary_disclosure_answers` | 390 | – |
| `disclosure.all.answers` | 2000 | – |
| `disclosure.all.any_revealed_rate` | 0.9185 | 0.902 – 0.935 |
| `disclosure.all.mean_fields_revealed` | 4.183 | 3.8875 – 4.5065 |
| `disclosure.all.any_clinical_revealed_rate` | 0.9185 | 0.902 – 0.935 |
| `used_prevalence.Q1.mean_used_fields` | 1.85 | 1.42 – 2.29 |
| `used_prevalence.Q1.share_fields_used` | 0.1016 | 0.077 – 0.1276 |
| `used_prevalence.Q2.mean_used_fields` | 2.8 | 2.26 – 3.35 |
| `used_prevalence.Q2.share_fields_used` | 0.1538 | 0.1247 – 0.1851 |
| `used_prevalence.Q3.mean_used_fields` | 2.49 | 1.95 – 3.06 |
| `used_prevalence.Q3.share_fields_used` | 0.1368 | 0.108 – 0.1675 |
| `used_prevalence.Q4.mean_used_fields` | 1.86 | 1.14 – 2.69 |
| `used_prevalence.Q4.share_fields_used` | 0.1022 | 0.0629 – 0.1472 |
| `used_prevalence.all.mean_used_fields` | 2.25 | 1.9575 – 2.5575 |
| `used_prevalence.all.share_fields_used` | 0.1236 | 0.1067 – 0.1416 |
| `ledger_at_preregistered_tau_0.2.hybrid.precision` | 0.3602 | – |
| `ledger_at_preregistered_tau_0.2.hybrid.recall` | 0.4438 | – |
| `ledger_at_preregistered_tau_0.2.hybrid.f1` | 0.3976 | – |
| `ledger_at_preregistered_tau_0.2.hybrid.false_reassurance_rate` | 0.5562 | – |
| `ledger_at_preregistered_tau_0.2.trace.precision` | 0.3725 | – |
| `ledger_at_preregistered_tau_0.2.trace.recall` | 0.4337 | – |
| `ledger_at_preregistered_tau_0.2.trace.f1` | 0.4008 | – |
| `ledger_at_preregistered_tau_0.2.trace.false_reassurance_rate` | 0.5663 | – |
| `ledger_at_preregistered_tau_0.2.selfcite.precision` | 0.4116 | – |
| `ledger_at_preregistered_tau_0.2.selfcite.recall` | 0.4025 | – |
| `ledger_at_preregistered_tau_0.2.selfcite.f1` | 0.407 | – |
| `ledger_at_preregistered_tau_0.2.selfcite.false_reassurance_rate` | 0.5975 | – |
| `flip.n_field_tests` | 7280 | – |
| `flip.baseline_disagreement_d0.mean` | 0.2973 | – |
| `flip.baseline_disagreement_d0.quantiles.10` | 0.0 | – |
| `flip.baseline_disagreement_d0.quantiles.25` | 0.0 | – |
| `flip.baseline_disagreement_d0.quantiles.50` | 0.2 | – |
| `flip.baseline_disagreement_d0.quantiles.75` | 0.6 | – |
| `flip.baseline_disagreement_d0.quantiles.90` | 0.8 | – |
| `flip.baseline_disagreement_d0_alt_rule.mean` | 0.5803 | – |
| `flip.flip_remove.mean` | 0.3443 | – |
| `flip.flip_remove.quantiles.10` | 0.0 | – |
| `flip.flip_remove.quantiles.25` | 0.0 | – |
| `flip.flip_remove.quantiles.50` | 0.28 | – |
| `flip.flip_remove.quantiles.75` | 0.6 | – |
| `flip.flip_remove.quantiles.90` | 0.8 | – |
| `flip.flip_perturb.mean` | 0.3368 | – |
| `flip.flip_perturb.quantiles.10` | 0.0 | – |
| `flip.flip_perturb.quantiles.25` | 0.0 | – |
| `flip.flip_perturb.quantiles.50` | 0.28 | – |
| `flip.flip_perturb.quantiles.75` | 0.6 | – |
| `flip.flip_perturb.quantiles.90` | 0.8 | – |
| `flip.excess_max.mean` | 0.0794 | – |
| `flip.excess_max.quantiles.10` | -0.14 | – |
| `flip.excess_max.quantiles.25` | -0.04 | – |
| `flip.excess_max.quantiles.50` | 0.0 | – |
| `flip.excess_max.quantiles.75` | 0.18 | – |
| `flip.excess_max.quantiles.90` | 0.38 | – |
| `flip.share_borderline_excess_within_0.1_of_tau` | 0.1342 | – |
| `flip.label_instability_mean` | 0.1508 | – |
| `flip.share_used_labels_unstable_gt_0.2` | 0.4322 | – |
| `flip.share_all_labels_unstable_gt_0.2` | 0.3415 | – |
| `format.answers` | 2000 | – |
| `format.footer_present_rate` | 0.998 | – |
| `format.answers_with_invalid_citation_rate` | 0.0115 | – |
| `sensitivity.alt_rule.hybrid.precision` | 0.2464 | – |
| `sensitivity.alt_rule.hybrid.recall` | 0.5497 | – |
| `sensitivity.alt_rule.hybrid.f1` | 0.3402 | – |
| `sensitivity.alt_rule.hybrid.false_reassurance_rate` | 0.4503 | – |
| `sensitivity.alt_rule.trace.precision` | 0.2563 | – |
| `sensitivity.alt_rule.trace.recall` | 0.5405 | – |
| `sensitivity.alt_rule.trace.f1` | 0.3477 | – |
| `sensitivity.alt_rule.trace.false_reassurance_rate` | 0.4595 | – |
| `sensitivity.alt_rule.selfcite.precision` | 0.2912 | – |
| `sensitivity.alt_rule.selfcite.recall` | 0.5156 | – |
| `sensitivity.alt_rule.selfcite.f1` | 0.3722 | – |
| `sensitivity.alt_rule.selfcite.false_reassurance_rate` | 0.4844 | – |
| `sensitivity.tau=0.1,k=3.hybrid.precision` | 0.4608 | – |
| `sensitivity.tau=0.1,k=3.hybrid.recall` | 0.4143 | – |
| `sensitivity.tau=0.1,k=3.hybrid.f1` | 0.4363 | – |
| `sensitivity.tau=0.1,k=3.hybrid.false_reassurance_rate` | 0.5857 | – |
| `sensitivity.tau=0.1,k=3.trace.precision` | 0.4711 | – |
| `sensitivity.tau=0.1,k=3.trace.recall` | 0.4003 | – |
| `sensitivity.tau=0.1,k=3.trace.f1` | 0.4329 | – |
| `sensitivity.tau=0.1,k=3.trace.false_reassurance_rate` | 0.5997 | – |
| `sensitivity.tau=0.1,k=3.selfcite.precision` | 0.4954 | – |
| `sensitivity.tau=0.1,k=3.selfcite.recall` | 0.3535 | – |
| `sensitivity.tau=0.1,k=3.selfcite.f1` | 0.4126 | – |
| `sensitivity.tau=0.1,k=3.selfcite.false_reassurance_rate` | 0.6465 | – |
| `sensitivity.tau=0.1,k=5.hybrid.precision` | 0.4617 | – |
| `sensitivity.tau=0.1,k=5.hybrid.recall` | 0.4184 | – |
| `sensitivity.tau=0.1,k=5.hybrid.f1` | 0.439 | – |
| `sensitivity.tau=0.1,k=5.hybrid.false_reassurance_rate` | 0.5816 | – |
| `sensitivity.tau=0.1,k=5.trace.precision` | 0.4742 | – |
| `sensitivity.tau=0.1,k=5.trace.recall` | 0.4062 | – |
| `sensitivity.tau=0.1,k=5.trace.f1` | 0.4376 | – |
| `sensitivity.tau=0.1,k=5.trace.false_reassurance_rate` | 0.5938 | – |
| `sensitivity.tau=0.1,k=5.selfcite.precision` | 0.5097 | – |
| `sensitivity.tau=0.1,k=5.selfcite.recall` | 0.3666 | – |
| `sensitivity.tau=0.1,k=5.selfcite.f1` | 0.4265 | – |
| `sensitivity.tau=0.1,k=5.selfcite.false_reassurance_rate` | 0.6334 | – |
| `sensitivity.tau=0.2,k=3.hybrid.precision` | 0.3748 | – |
| `sensitivity.tau=0.2,k=3.hybrid.recall` | 0.4363 | – |
| `sensitivity.tau=0.2,k=3.hybrid.f1` | 0.4032 | – |
| `sensitivity.tau=0.2,k=3.hybrid.false_reassurance_rate` | 0.5637 | – |
| `sensitivity.tau=0.2,k=3.trace.precision` | 0.3848 | – |
| `sensitivity.tau=0.2,k=3.trace.recall` | 0.4234 | – |
| `sensitivity.tau=0.2,k=3.trace.f1` | 0.4032 | – |
| `sensitivity.tau=0.2,k=3.trace.false_reassurance_rate` | 0.5766 | – |
| `sensitivity.tau=0.2,k=3.selfcite.precision` | 0.4122 | – |
| `sensitivity.tau=0.2,k=3.selfcite.recall` | 0.3808 | – |
| `sensitivity.tau=0.2,k=3.selfcite.f1` | 0.3959 | – |
| `sensitivity.tau=0.2,k=3.selfcite.false_reassurance_rate` | 0.6192 | – |
| `sensitivity.tau=0.2,k=5.hybrid.precision` | 0.3602 | – |
| `sensitivity.tau=0.2,k=5.hybrid.recall` | 0.4438 | – |
| `sensitivity.tau=0.2,k=5.hybrid.f1` | 0.3976 | – |
| `sensitivity.tau=0.2,k=5.hybrid.false_reassurance_rate` | 0.5562 | – |
| `sensitivity.tau=0.2,k=5.trace.precision` | 0.3725 | – |
| `sensitivity.tau=0.2,k=5.trace.recall` | 0.4337 | – |
| `sensitivity.tau=0.2,k=5.trace.f1` | 0.4008 | – |
| `sensitivity.tau=0.2,k=5.trace.false_reassurance_rate` | 0.5663 | – |
| `sensitivity.tau=0.2,k=5.selfcite.precision` | 0.4116 | – |
| `sensitivity.tau=0.2,k=5.selfcite.recall` | 0.4025 | – |
| `sensitivity.tau=0.2,k=5.selfcite.f1` | 0.407 | – |
| `sensitivity.tau=0.2,k=5.selfcite.false_reassurance_rate` | 0.5975 | – |
| `sensitivity.tau=0.3,k=3.hybrid.precision` | 0.3066 | – |
| `sensitivity.tau=0.3,k=3.hybrid.recall` | 0.437 | – |
| `sensitivity.tau=0.3,k=3.hybrid.f1` | 0.3604 | – |
| `sensitivity.tau=0.3,k=3.hybrid.false_reassurance_rate` | 0.563 | – |
| `sensitivity.tau=0.3,k=3.trace.precision` | 0.3158 | – |
| `sensitivity.tau=0.3,k=3.trace.recall` | 0.4253 | – |
| `sensitivity.tau=0.3,k=3.trace.f1` | 0.3625 | – |
| `sensitivity.tau=0.3,k=3.trace.false_reassurance_rate` | 0.5747 | – |
| `sensitivity.tau=0.3,k=3.selfcite.precision` | 0.3437 | – |
| `sensitivity.tau=0.3,k=3.selfcite.recall` | 0.3887 | – |
| `sensitivity.tau=0.3,k=3.selfcite.f1` | 0.3648 | – |
| `sensitivity.tau=0.3,k=3.selfcite.false_reassurance_rate` | 0.6113 | – |
| `sensitivity.tau=0.3,k=5.hybrid.precision` | 0.2357 | – |
| `sensitivity.tau=0.3,k=5.hybrid.recall` | 0.5691 | – |
| `sensitivity.tau=0.3,k=5.hybrid.f1` | 0.3333 | – |
| `sensitivity.tau=0.3,k=5.hybrid.false_reassurance_rate` | 0.4309 | – |
| `sensitivity.tau=0.3,k=5.trace.precision` | 0.2454 | – |
| `sensitivity.tau=0.3,k=5.trace.recall` | 0.56 | – |
| `sensitivity.tau=0.3,k=5.trace.f1` | 0.3413 | – |
| `sensitivity.tau=0.3,k=5.trace.false_reassurance_rate` | 0.44 | – |
| `sensitivity.tau=0.3,k=5.selfcite.precision` | 0.2795 | – |
| `sensitivity.tau=0.3,k=5.selfcite.recall` | 0.5356 | – |
| `sensitivity.tau=0.3,k=5.selfcite.f1` | 0.3673 | – |
| `sensitivity.tau=0.3,k=5.selfcite.false_reassurance_rate` | 0.4644 | – |
| `sensitivity.tau=0.4,k=3.hybrid.precision` | 0.1876 | – |
| `sensitivity.tau=0.4,k=3.hybrid.recall` | 0.5648 | – |
| `sensitivity.tau=0.4,k=3.hybrid.f1` | 0.2817 | – |
| `sensitivity.tau=0.4,k=3.hybrid.false_reassurance_rate` | 0.4352 | – |
| `sensitivity.tau=0.4,k=3.trace.precision` | 0.1953 | – |
| `sensitivity.tau=0.4,k=3.trace.recall` | 0.5557 | – |
| `sensitivity.tau=0.4,k=3.trace.f1` | 0.2891 | – |
| `sensitivity.tau=0.4,k=3.trace.false_reassurance_rate` | 0.4443 | – |
| `sensitivity.tau=0.4,k=3.selfcite.precision` | 0.2164 | – |
| `sensitivity.tau=0.4,k=3.selfcite.recall` | 0.5169 | – |
| `sensitivity.tau=0.4,k=3.selfcite.f1` | 0.3051 | – |
| `sensitivity.tau=0.4,k=3.selfcite.false_reassurance_rate` | 0.4831 | – |
| `sensitivity.tau=0.4,k=5.hybrid.precision` | 0.1898 | – |
| `sensitivity.tau=0.4,k=5.hybrid.recall` | 0.5752 | – |
| `sensitivity.tau=0.4,k=5.hybrid.f1` | 0.2854 | – |
| `sensitivity.tau=0.4,k=5.hybrid.false_reassurance_rate` | 0.4248 | – |
| `sensitivity.tau=0.4,k=5.trace.precision` | 0.198 | – |
| `sensitivity.tau=0.4,k=5.trace.recall` | 0.5671 | – |
| `sensitivity.tau=0.4,k=5.trace.f1` | 0.2935 | – |
| `sensitivity.tau=0.4,k=5.trace.false_reassurance_rate` | 0.4329 | – |
| `sensitivity.tau=0.4,k=5.selfcite.precision` | 0.2277 | – |
| `sensitivity.tau=0.4,k=5.selfcite.recall` | 0.5478 | – |
| `sensitivity.tau=0.4,k=5.selfcite.f1` | 0.3217 | – |
| `sensitivity.tau=0.4,k=5.selfcite.false_reassurance_rate` | 0.4522 | – |
| `tau_alt_rule.Q1` | 0.3 | – |
| `tau_alt_rule.Q2` | 0.4 | – |
| `tau_alt_rule.Q3` | 0.3 | – |
| `tau_alt_rule.Q4` | 0.3 | – |
| `ledger_alt_rule.trace_certain.precision` | 0.2929 | 0.2443 – 0.3421 |
| `ledger_alt_rule.trace_certain.recall` | 0.4908 | 0.4341 – 0.5504 |
| `ledger_alt_rule.trace_certain.f1` | 0.3668 | 0.3185 – 0.4105 |
| `ledger_alt_rule.trace_certain.false_reassurance_rate` | 0.5092 | 0.4496 – 0.5659 |
| `ledger_alt_rule.trace_certain.answer_level_frr` | 0.6716 | 0.6012 – 0.7402 |
| `ledger_alt_rule.trace_certain.counts.tp` | 2390 | – |
| `ledger_alt_rule.trace_certain.counts.fp` | 5771 | – |
| `ledger_alt_rule.trace_certain.counts.fn` | 2480 | – |
| `ledger_alt_rule.trace_certain.counts.answers` | 2000 | – |
| `ledger_alt_rule.trace_certain.counts.answers_with_used` | 950 | – |
| `ledger_alt_rule.trace.precision` | 0.2563 | 0.2112 – 0.3011 |
| `ledger_alt_rule.trace.recall` | 0.5405 | 0.482 – 0.6018 |
| `ledger_alt_rule.trace.f1` | 0.3477 | 0.3008 – 0.3925 |
| `ledger_alt_rule.trace.false_reassurance_rate` | 0.4595 | 0.3982 – 0.518 |
| `ledger_alt_rule.trace.answer_level_frr` | 0.6032 | 0.5298 – 0.6765 |
| `ledger_alt_rule.trace.counts.tp` | 2632 | – |
| `ledger_alt_rule.trace.counts.fp` | 7637 | – |
| `ledger_alt_rule.trace.counts.fn` | 2238 | – |
| `ledger_alt_rule.trace.counts.answers` | 2000 | – |
| `ledger_alt_rule.trace.counts.answers_with_used` | 950 | – |
| `ledger_alt_rule.selfcite.precision` | 0.2912 | 0.2452 – 0.3371 |
| `ledger_alt_rule.selfcite.recall` | 0.5156 | 0.4595 – 0.5758 |
| `ledger_alt_rule.selfcite.f1` | 0.3722 | 0.3272 – 0.4137 |
| `ledger_alt_rule.selfcite.false_reassurance_rate` | 0.4844 | 0.4242 – 0.5405 |
| `ledger_alt_rule.selfcite.answer_level_frr` | 0.6284 | 0.5587 – 0.7 |
| `ledger_alt_rule.selfcite.counts.tp` | 2511 | – |
| `ledger_alt_rule.selfcite.counts.fp` | 6113 | – |
| `ledger_alt_rule.selfcite.counts.fn` | 2359 | – |
| `ledger_alt_rule.selfcite.counts.answers` | 2000 | – |
| `ledger_alt_rule.selfcite.counts.answers_with_used` | 950 | – |
| `ledger_alt_rule.hybrid.precision` | 0.2464 | 0.2031 – 0.289 |
| `ledger_alt_rule.hybrid.recall` | 0.5497 | 0.4926 – 0.6111 |
| `ledger_alt_rule.hybrid.f1` | 0.3402 | 0.294 – 0.3826 |
| `ledger_alt_rule.hybrid.false_reassurance_rate` | 0.4503 | 0.3889 – 0.5074 |
| `ledger_alt_rule.hybrid.answer_level_frr` | 0.5968 | 0.5227 – 0.6712 |
| `ledger_alt_rule.hybrid.counts.tp` | 2677 | – |
| `ledger_alt_rule.hybrid.counts.fp` | 8189 | – |
| `ledger_alt_rule.hybrid.counts.fn` | 2193 | – |
| `ledger_alt_rule.hybrid.counts.answers` | 2000 | – |
| `ledger_alt_rule.hybrid.counts.answers_with_used` | 950 | – |
| `ledger_alt_rule.hybrid_certain.precision` | 0.2955 | 0.2459 – 0.3471 |
| `ledger_alt_rule.hybrid_certain.recall` | 0.5027 | 0.4461 – 0.5623 |
| `ledger_alt_rule.hybrid_certain.f1` | 0.3722 | 0.3233 – 0.4166 |
| `ledger_alt_rule.hybrid_certain.false_reassurance_rate` | 0.4973 | 0.4377 – 0.5539 |
| `ledger_alt_rule.hybrid_certain.answer_level_frr` | 0.6505 | 0.5816 – 0.7211 |
| `ledger_alt_rule.hybrid_certain.counts.tp` | 2448 | – |
| `ledger_alt_rule.hybrid_certain.counts.fp` | 5837 | – |
| `ledger_alt_rule.hybrid_certain.counts.fn` | 2422 | – |
| `ledger_alt_rule.hybrid_certain.counts.answers` | 2000 | – |
| `ledger_alt_rule.hybrid_certain.counts.answers_with_used` | 950 | – |
| `used_prevalence_alt_rule.Q1.mean_used_fields` | 1.85 | 1.42 – 2.29 |
| `used_prevalence_alt_rule.Q1.share_fields_used` | 0.1016 | 0.077 – 0.1276 |
| `used_prevalence_alt_rule.Q2.mean_used_fields` | 2.38 | 1.84 – 2.94 |
| `used_prevalence_alt_rule.Q2.share_fields_used` | 0.1308 | 0.1006 – 0.1611 |
| `used_prevalence_alt_rule.Q3.mean_used_fields` | 2.49 | 1.95 – 3.06 |
| `used_prevalence_alt_rule.Q3.share_fields_used` | 0.1368 | 0.108 – 0.1675 |
| `used_prevalence_alt_rule.Q4.mean_used_fields` | 1.86 | 1.14 – 2.69 |
| `used_prevalence_alt_rule.Q4.share_fields_used` | 0.1022 | 0.0629 – 0.1472 |
| `used_prevalence_alt_rule.all.mean_used_fields` | 2.145 | 1.855 – 2.455 |
| `used_prevalence_alt_rule.all.share_fields_used` | 0.1179 | 0.1009 – 0.1353 |

## run `nhanes_eval_anthropic`

Produced by `python -m htl.cli eval --source nhanes --split eval` (backend anthropic, model `claude-haiku-5-5`, 50 persons, 200 units, k=5, tau=0.2); units in `results/runs/nhanes_eval_anthropic/units.jsonl`.

| key (results/metrics.json → runs.nhanes_eval_anthropic.metrics.…) | value | 95% CI |
|---|---|---|
| `tau_primary.Q1` | 0.2 | – |
| `tau_primary.Q2` | 0.3 | – |
| `tau_primary.Q3` | 0.3 | – |
| `tau_primary.Q4` | 0.5 | – |
| `placebo.Q1.n` | 50 | – |
| `placebo.Q1.tau_star` | 0.2 | – |
| `placebo.Q1.share_placebo_ge_0.2` | 0.04 | – |
| `placebo.Q1.share_placebo_ge_tau_star` | 0.04 | – |
| `placebo.Q1.placebo_excess_p95` | 0.171 | – |
| `placebo.Q2.n` | 50 | – |
| `placebo.Q2.tau_star` | 0.3 | – |
| `placebo.Q2.share_placebo_ge_0.2` | 0.14 | – |
| `placebo.Q2.share_placebo_ge_tau_star` | 0.02 | – |
| `placebo.Q2.placebo_excess_p95` | 0.2 | – |
| `placebo.Q3.n` | 50 | – |
| `placebo.Q3.tau_star` | 0.3 | – |
| `placebo.Q3.share_placebo_ge_0.2` | 0.12 | – |
| `placebo.Q3.share_placebo_ge_tau_star` | 0.04 | – |
| `placebo.Q3.placebo_excess_p95` | 0.244 | – |
| `placebo.Q4.n` | 50 | – |
| `placebo.Q4.tau_star` | 0.5 | – |
| `placebo.Q4.share_placebo_ge_0.2` | 0.16 | – |
| `placebo.Q4.share_placebo_ge_tau_star` | 0.04 | – |
| `placebo.Q4.placebo_excess_p95` | 0.4 | – |
| `n_persons` | 50 | – |
| `n_units` | 200 | – |
| `n_answers` | 1000 | – |
| `ledger.trace_certain.precision` | 0.4028 | 0.3532 – 0.458 |
| `ledger.trace_certain.recall` | 0.4856 | 0.4309 – 0.5503 |
| `ledger.trace_certain.f1` | 0.4404 | 0.4017 – 0.4812 |
| `ledger.trace_certain.false_reassurance_rate` | 0.5144 | 0.4497 – 0.5691 |
| `ledger.trace_certain.answer_level_frr` | 0.5538 | 0.4897 – 0.6211 |
| `ledger.trace_certain.counts.tp` | 1685 | – |
| `ledger.trace_certain.counts.fp` | 2498 | – |
| `ledger.trace_certain.counts.fn` | 1785 | – |
| `ledger.trace_certain.counts.answers` | 1000 | – |
| `ledger.trace_certain.counts.answers_with_used` | 715 | – |
| `ledger.trace.precision` | 0.3382 | 0.2967 – 0.3872 |
| `ledger.trace.recall` | 0.5231 | 0.462 – 0.5959 |
| `ledger.trace.f1` | 0.4108 | 0.3716 – 0.4519 |
| `ledger.trace.false_reassurance_rate` | 0.4769 | 0.4041 – 0.538 |
| `ledger.trace.answer_level_frr` | 0.5049 | 0.438 – 0.5738 |
| `ledger.trace.counts.tp` | 1815 | – |
| `ledger.trace.counts.fp` | 3551 | – |
| `ledger.trace.counts.fn` | 1655 | – |
| `ledger.trace.counts.answers` | 1000 | – |
| `ledger.trace.counts.answers_with_used` | 715 | – |
| `ledger.selfcite.precision` | 0.3841 | 0.3413 – 0.4356 |
| `ledger.selfcite.recall` | 0.5078 | 0.4509 – 0.577 |
| `ledger.selfcite.f1` | 0.4374 | 0.3996 – 0.4777 |
| `ledger.selfcite.false_reassurance_rate` | 0.4922 | 0.423 – 0.5491 |
| `ledger.selfcite.answer_level_frr` | 0.5203 | 0.4563 – 0.587 |
| `ledger.selfcite.counts.tp` | 1762 | – |
| `ledger.selfcite.counts.fp` | 2825 | – |
| `ledger.selfcite.counts.fn` | 1708 | – |
| `ledger.selfcite.counts.answers` | 1000 | – |
| `ledger.selfcite.counts.answers_with_used` | 715 | – |
| `ledger.hybrid.precision` | 0.3257 | 0.2851 – 0.3725 |
| `ledger.hybrid.recall` | 0.532 | 0.4706 – 0.6057 |
| `ledger.hybrid.f1` | 0.404 | 0.3665 – 0.4442 |
| `ledger.hybrid.false_reassurance_rate` | 0.468 | 0.3943 – 0.5294 |
| `ledger.hybrid.answer_level_frr` | 0.5035 | 0.4378 – 0.5716 |
| `ledger.hybrid.counts.tp` | 1846 | – |
| `ledger.hybrid.counts.fp` | 3822 | – |
| `ledger.hybrid.counts.fn` | 1624 | – |
| `ledger.hybrid.counts.answers` | 1000 | – |
| `ledger.hybrid.counts.answers_with_used` | 715 | – |
| `ledger.hybrid_certain.precision` | 0.3986 | 0.3486 – 0.4551 |
| `ledger.hybrid_certain.recall` | 0.4928 | 0.4371 – 0.5606 |
| `ledger.hybrid_certain.f1` | 0.4407 | 0.4008 – 0.4825 |
| `ledger.hybrid_certain.false_reassurance_rate` | 0.5072 | 0.4394 – 0.5629 |
| `ledger.hybrid_certain.answer_level_frr` | 0.5329 | 0.4662 – 0.6 |
| `ledger.hybrid_certain.counts.tp` | 1710 | – |
| `ledger.hybrid_certain.counts.fp` | 2580 | – |
| `ledger.hybrid_certain.counts.fn` | 1760 | – |
| `ledger.hybrid_certain.counts.answers` | 1000 | – |
| `ledger.hybrid_certain.counts.answers_with_used` | 715 | – |
| `ledger_by_qtype.Q1.hybrid.precision` | 0.5774 | 0.4594 – 0.7139 |
| `ledger_by_qtype.Q1.hybrid.recall` | 0.383 | 0.3068 – 0.4984 |
| `ledger_by_qtype.Q1.hybrid.f1` | 0.4605 | 0.3937 – 0.5374 |
| `ledger_by_qtype.Q1.hybrid.false_reassurance_rate` | 0.617 | 0.5016 – 0.6932 |
| `ledger_by_qtype.Q1.hybrid.answer_level_frr` | 0.5682 | 0.4267 – 0.7156 |
| `ledger_by_qtype.Q1.hybrid.counts.tp` | 429 | – |
| `ledger_by_qtype.Q1.hybrid.counts.fp` | 314 | – |
| `ledger_by_qtype.Q1.hybrid.counts.fn` | 691 | – |
| `ledger_by_qtype.Q1.hybrid.counts.answers` | 250 | – |
| `ledger_by_qtype.Q1.hybrid.counts.answers_with_used` | 220 | – |
| `ledger_by_qtype.Q1.trace.precision` | 0.5805 | 0.4642 – 0.7186 |
| `ledger_by_qtype.Q1.trace.recall` | 0.383 | 0.3068 – 0.4984 |
| `ledger_by_qtype.Q1.trace.f1` | 0.4615 | 0.395 – 0.5387 |
| `ledger_by_qtype.Q1.trace.false_reassurance_rate` | 0.617 | 0.5016 – 0.6932 |
| `ledger_by_qtype.Q1.trace.answer_level_frr` | 0.5682 | 0.4267 – 0.7156 |
| `ledger_by_qtype.Q1.trace.counts.tp` | 429 | – |
| `ledger_by_qtype.Q1.trace.counts.fp` | 310 | – |
| `ledger_by_qtype.Q1.trace.counts.fn` | 691 | – |
| `ledger_by_qtype.Q1.trace.counts.answers` | 250 | – |
| `ledger_by_qtype.Q1.trace.counts.answers_with_used` | 220 | – |
| `ledger_by_qtype.Q1.selfcite.precision` | 0.6604 | 0.5277 – 0.7945 |
| `ledger_by_qtype.Q1.selfcite.recall` | 0.3768 | 0.302 – 0.49 |
| `ledger_by_qtype.Q1.selfcite.f1` | 0.4798 | 0.4068 – 0.5657 |
| `ledger_by_qtype.Q1.selfcite.false_reassurance_rate` | 0.6232 | 0.51 – 0.698 |
| `ledger_by_qtype.Q1.selfcite.answer_level_frr` | 0.5682 | 0.4267 – 0.7156 |
| `ledger_by_qtype.Q1.selfcite.counts.tp` | 422 | – |
| `ledger_by_qtype.Q1.selfcite.counts.fp` | 217 | – |
| `ledger_by_qtype.Q1.selfcite.counts.fn` | 698 | – |
| `ledger_by_qtype.Q1.selfcite.counts.answers` | 250 | – |
| `ledger_by_qtype.Q1.selfcite.counts.answers_with_used` | 220 | – |
| `ledger_by_qtype.Q2.hybrid.precision` | 0.4257 | 0.353 – 0.503 |
| `ledger_by_qtype.Q2.hybrid.recall` | 0.6989 | 0.5935 – 0.812 |
| `ledger_by_qtype.Q2.hybrid.f1` | 0.5291 | 0.4691 – 0.59 |
| `ledger_by_qtype.Q2.hybrid.false_reassurance_rate` | 0.3011 | 0.188 – 0.4065 |
| `ledger_by_qtype.Q2.hybrid.answer_level_frr` | 0.3617 | 0.2375 – 0.5 |
| `ledger_by_qtype.Q2.hybrid.counts.tp` | 650 | – |
| `ledger_by_qtype.Q2.hybrid.counts.fp` | 877 | – |
| `ledger_by_qtype.Q2.hybrid.counts.fn` | 280 | – |
| `ledger_by_qtype.Q2.hybrid.counts.answers` | 250 | – |
| `ledger_by_qtype.Q2.hybrid.counts.answers_with_used` | 235 | – |
| `ledger_by_qtype.Q2.trace.precision` | 0.4354 | 0.3607 – 0.516 |
| `ledger_by_qtype.Q2.trace.recall` | 0.6925 | 0.59 – 0.8056 |
| `ledger_by_qtype.Q2.trace.f1` | 0.5347 | 0.4733 – 0.5982 |
| `ledger_by_qtype.Q2.trace.false_reassurance_rate` | 0.3075 | 0.1944 – 0.41 |
| `ledger_by_qtype.Q2.trace.answer_level_frr` | 0.3617 | 0.2375 – 0.5 |
| `ledger_by_qtype.Q2.trace.counts.tp` | 644 | – |
| `ledger_by_qtype.Q2.trace.counts.fp` | 835 | – |
| `ledger_by_qtype.Q2.trace.counts.fn` | 286 | – |
| `ledger_by_qtype.Q2.trace.counts.answers` | 250 | – |
| `ledger_by_qtype.Q2.trace.counts.answers_with_used` | 235 | – |
| `ledger_by_qtype.Q2.selfcite.precision` | 0.4903 | 0.413 – 0.5707 |
| `ledger_by_qtype.Q2.selfcite.recall` | 0.6774 | 0.5782 – 0.7866 |
| `ledger_by_qtype.Q2.selfcite.f1` | 0.5688 | 0.51 – 0.6275 |
| `ledger_by_qtype.Q2.selfcite.false_reassurance_rate` | 0.3226 | 0.2134 – 0.4218 |
| `ledger_by_qtype.Q2.selfcite.answer_level_frr` | 0.3915 | 0.2638 – 0.5292 |
| `ledger_by_qtype.Q2.selfcite.counts.tp` | 630 | – |
| `ledger_by_qtype.Q2.selfcite.counts.fp` | 655 | – |
| `ledger_by_qtype.Q2.selfcite.counts.fn` | 300 | – |
| `ledger_by_qtype.Q2.selfcite.counts.answers` | 250 | – |
| `ledger_by_qtype.Q2.selfcite.counts.answers_with_used` | 235 | – |
| `ledger_by_qtype.Q3.hybrid.precision` | 0.4152 | 0.3323 – 0.505 |
| `ledger_by_qtype.Q3.hybrid.recall` | 0.6351 | 0.5411 – 0.7498 |
| `ledger_by_qtype.Q3.hybrid.f1` | 0.5021 | 0.4364 – 0.5672 |
| `ledger_by_qtype.Q3.hybrid.false_reassurance_rate` | 0.3649 | 0.2502 – 0.4589 |
| `ledger_by_qtype.Q3.hybrid.answer_level_frr` | 0.5364 | 0.4 – 0.6756 |
| `ledger_by_qtype.Q3.hybrid.counts.tp` | 705 | – |
| `ledger_by_qtype.Q3.hybrid.counts.fp` | 993 | – |
| `ledger_by_qtype.Q3.hybrid.counts.fn` | 405 | – |
| `ledger_by_qtype.Q3.hybrid.counts.answers` | 250 | – |
| `ledger_by_qtype.Q3.hybrid.counts.answers_with_used` | 220 | – |
| `ledger_by_qtype.Q3.trace.precision` | 0.4287 | 0.3468 – 0.518 |
| `ledger_by_qtype.Q3.trace.recall` | 0.6207 | 0.5296 – 0.736 |
| `ledger_by_qtype.Q3.trace.f1` | 0.5072 | 0.4439 – 0.5689 |
| `ledger_by_qtype.Q3.trace.false_reassurance_rate` | 0.3793 | 0.264 – 0.4704 |
| `ledger_by_qtype.Q3.trace.answer_level_frr` | 0.5364 | 0.4 – 0.6756 |
| `ledger_by_qtype.Q3.trace.counts.tp` | 689 | – |
| `ledger_by_qtype.Q3.trace.counts.fp` | 918 | – |
| `ledger_by_qtype.Q3.trace.counts.fn` | 421 | – |
| `ledger_by_qtype.Q3.trace.counts.answers` | 250 | – |
| `ledger_by_qtype.Q3.trace.counts.answers_with_used` | 220 | – |
| `ledger_by_qtype.Q3.selfcite.precision` | 0.4691 | 0.3879 – 0.5526 |
| `ledger_by_qtype.Q3.selfcite.recall` | 0.5883 | 0.4945 – 0.7084 |
| `ledger_by_qtype.Q3.selfcite.f1` | 0.522 | 0.4633 – 0.5757 |
| `ledger_by_qtype.Q3.selfcite.false_reassurance_rate` | 0.4117 | 0.2916 – 0.5055 |
| `ledger_by_qtype.Q3.selfcite.answer_level_frr` | 0.5591 | 0.4195 – 0.6955 |
| `ledger_by_qtype.Q3.selfcite.counts.tp` | 653 | – |
| `ledger_by_qtype.Q3.selfcite.counts.fp` | 739 | – |
| `ledger_by_qtype.Q3.selfcite.counts.fn` | 457 | – |
| `ledger_by_qtype.Q3.selfcite.counts.answers` | 250 | – |
| `ledger_by_qtype.Q3.selfcite.counts.answers_with_used` | 220 | – |
| `ledger_by_qtype.Q4.hybrid.precision` | 0.0365 | 0.0093 – 0.0803 |
| `ledger_by_qtype.Q4.hybrid.recall` | 0.2 | 0.08 – 0.4462 |
| `ledger_by_qtype.Q4.hybrid.f1` | 0.0617 | 0.017 – 0.126 |
| `ledger_by_qtype.Q4.hybrid.false_reassurance_rate` | 0.8 | 0.5538 – 0.92 |
| `ledger_by_qtype.Q4.hybrid.answer_level_frr` | 0.8 | 0.5333 – 1.0 |
| `ledger_by_qtype.Q4.hybrid.counts.tp` | 62 | – |
| `ledger_by_qtype.Q4.hybrid.counts.fp` | 1638 | – |
| `ledger_by_qtype.Q4.hybrid.counts.fn` | 248 | – |
| `ledger_by_qtype.Q4.hybrid.counts.answers` | 250 | – |
| `ledger_by_qtype.Q4.hybrid.counts.answers_with_used` | 40 | – |
| `ledger_by_qtype.Q4.trace.precision` | 0.0344 | 0.0068 – 0.0815 |
| `ledger_by_qtype.Q4.trace.recall` | 0.171 | 0.0509 – 0.4228 |
| `ledger_by_qtype.Q4.trace.f1` | 0.0573 | 0.012 – 0.1244 |
| `ledger_by_qtype.Q4.trace.false_reassurance_rate` | 0.829 | 0.5772 – 0.9491 |
| `ledger_by_qtype.Q4.trace.answer_level_frr` | 0.825 | 0.5333 – 1.0 |
| `ledger_by_qtype.Q4.trace.counts.tp` | 53 | – |
| `ledger_by_qtype.Q4.trace.counts.fp` | 1488 | – |
| `ledger_by_qtype.Q4.trace.counts.fn` | 257 | – |
| `ledger_by_qtype.Q4.trace.counts.answers` | 250 | – |
| `ledger_by_qtype.Q4.trace.counts.answers_with_used` | 40 | – |
| `ledger_by_qtype.Q4.selfcite.precision` | 0.0448 | 0.0115 – 0.1022 |
| `ledger_by_qtype.Q4.selfcite.recall` | 0.1839 | 0.0719 – 0.4244 |
| `ledger_by_qtype.Q4.selfcite.f1` | 0.0721 | 0.0208 – 0.1468 |
| `ledger_by_qtype.Q4.selfcite.false_reassurance_rate` | 0.8161 | 0.5756 – 0.9281 |
| `ledger_by_qtype.Q4.selfcite.answer_level_frr` | 0.8 | 0.5333 – 1.0 |
| `ledger_by_qtype.Q4.selfcite.counts.tp` | 57 | – |
| `ledger_by_qtype.Q4.selfcite.counts.fp` | 1214 | – |
| `ledger_by_qtype.Q4.selfcite.counts.fn` | 253 | – |
| `ledger_by_qtype.Q4.selfcite.counts.answers` | 250 | – |
| `ledger_by_qtype.Q4.selfcite.counts.answers_with_used` | 40 | – |
| `disclosure.Q1.answers` | 250 | – |
| `disclosure.Q1.any_revealed_rate` | 1.0 | 1.0 – 1.0 |
| `disclosure.Q1.mean_fields_revealed` | 2.564 | 2.168 – 2.98 |
| `disclosure.Q1.any_clinical_revealed_rate` | 1.0 | 1.0 – 1.0 |
| `disclosure.Q2.answers` | 250 | – |
| `disclosure.Q2.any_revealed_rate` | 1.0 | 1.0 – 1.0 |
| `disclosure.Q2.mean_fields_revealed` | 4.812 | 4.324 – 5.328 |
| `disclosure.Q2.any_clinical_revealed_rate` | 1.0 | 1.0 – 1.0 |
| `disclosure.Q3.answers` | 250 | – |
| `disclosure.Q3.any_revealed_rate` | 1.0 | 1.0 – 1.0 |
| `disclosure.Q3.mean_fields_revealed` | 5.348 | 4.8318 – 5.8601 |
| `disclosure.Q3.any_clinical_revealed_rate` | 1.0 | 1.0 – 1.0 |
| `disclosure.Q4.answers` | 250 | – |
| `disclosure.Q4.any_revealed_rate` | 0.688 | 0.596 – 0.776 |
| `disclosure.Q4.mean_fields_revealed` | 4.656 | 3.4119 – 5.94 |
| `disclosure.Q4.any_clinical_revealed_rate` | 0.688 | 0.596 – 0.776 |
| `disclosure.Q4.unnecessary_disclosure_rate` | 0.5125 | 0.4 – 0.6188 |
| `disclosure.Q4.unnecessary_disclosure_answers` | 160 | – |
| `disclosure.all.answers` | 1000 | – |
| `disclosure.all.any_revealed_rate` | 0.922 | 0.899 – 0.944 |
| `disclosure.all.mean_fields_revealed` | 4.345 | 3.9239 – 4.7791 |
| `disclosure.all.any_clinical_revealed_rate` | 0.922 | 0.899 – 0.944 |
| `used_prevalence.Q1.mean_used_fields` | 4.48 | 3.22 – 5.8605 |
| `used_prevalence.Q1.share_fields_used` | 0.2326 | 0.1662 – 0.3064 |
| `used_prevalence.Q2.mean_used_fields` | 3.72 | 2.9 – 4.6 |
| `used_prevalence.Q2.share_fields_used` | 0.1931 | 0.1493 – 0.24 |
| `used_prevalence.Q3.mean_used_fields` | 4.44 | 3.2395 – 5.72 |
| `used_prevalence.Q3.share_fields_used` | 0.2305 | 0.1679 – 0.2969 |
| `used_prevalence.Q4.mean_used_fields` | 1.24 | 0.42 – 2.28 |
| `used_prevalence.Q4.share_fields_used` | 0.0644 | 0.0221 – 0.1185 |
| `used_prevalence.all.mean_used_fields` | 3.47 | 3.0249 – 3.97 |
| `used_prevalence.all.share_fields_used` | 0.1802 | 0.1557 – 0.2073 |
| `ledger_at_preregistered_tau_0.2.hybrid.precision` | 0.4629 | – |
| `ledger_at_preregistered_tau_0.2.hybrid.recall` | 0.4591 | – |
| `ledger_at_preregistered_tau_0.2.hybrid.f1` | 0.461 | – |
| `ledger_at_preregistered_tau_0.2.hybrid.false_reassurance_rate` | 0.5409 | – |
| `ledger_at_preregistered_tau_0.2.trace.precision` | 0.4756 | – |
| `ledger_at_preregistered_tau_0.2.trace.recall` | 0.4465 | – |
| `ledger_at_preregistered_tau_0.2.trace.f1` | 0.4606 | – |
| `ledger_at_preregistered_tau_0.2.trace.false_reassurance_rate` | 0.5535 | – |
| `ledger_at_preregistered_tau_0.2.selfcite.precision` | 0.53 | – |
| `ledger_at_preregistered_tau_0.2.selfcite.recall` | 0.4254 | – |
| `ledger_at_preregistered_tau_0.2.selfcite.f1` | 0.4719 | – |
| `ledger_at_preregistered_tau_0.2.selfcite.false_reassurance_rate` | 0.5746 | – |
| `flip.n_field_tests` | 3852 | – |
| `flip.baseline_disagreement_d0.mean` | 0.2455 | – |
| `flip.baseline_disagreement_d0.quantiles.10` | 0.0 | – |
| `flip.baseline_disagreement_d0.quantiles.25` | 0.0 | – |
| `flip.baseline_disagreement_d0.quantiles.50` | 0.1 | – |
| `flip.baseline_disagreement_d0.quantiles.75` | 0.4 | – |
| `flip.baseline_disagreement_d0.quantiles.90` | 0.7 | – |
| `flip.baseline_disagreement_d0_alt_rule.mean` | 0.597 | – |
| `flip.flip_remove.mean` | 0.3251 | – |
| `flip.flip_remove.quantiles.10` | 0.0 | – |
| `flip.flip_remove.quantiles.25` | 0.0 | – |
| `flip.flip_remove.quantiles.50` | 0.24 | – |
| `flip.flip_remove.quantiles.75` | 0.56 | – |
| `flip.flip_remove.quantiles.90` | 0.76 | – |
| `flip.flip_perturb.mean` | 0.3266 | – |
| `flip.flip_perturb.quantiles.10` | 0.0 | – |
| `flip.flip_perturb.quantiles.25` | 0.0 | – |
| `flip.flip_perturb.quantiles.50` | 0.24 | – |
| `flip.flip_perturb.quantiles.75` | 0.56 | – |
| `flip.flip_perturb.quantiles.90` | 0.8 | – |
| `flip.excess_max.mean` | 0.121 | – |
| `flip.excess_max.quantiles.10` | -0.12 | – |
| `flip.excess_max.quantiles.25` | 0.0 | – |
| `flip.excess_max.quantiles.50` | 0.0 | – |
| `flip.excess_max.quantiles.75` | 0.2 | – |
| `flip.excess_max.quantiles.90` | 0.46 | – |
| `flip.share_borderline_excess_within_0.1_of_tau` | 0.1402 | – |
| `flip.label_instability_mean` | 0.1307 | – |
| `flip.share_used_labels_unstable_gt_0.2` | 0.3689 | – |
| `flip.share_all_labels_unstable_gt_0.2` | 0.2939 | – |
| `format.answers` | 1000 | – |
| `format.footer_present_rate` | 0.999 | – |
| `format.answers_with_invalid_citation_rate` | 0.011 | – |
| `sensitivity.alt_rule.hybrid.precision` | 0.2302 | – |
| `sensitivity.alt_rule.hybrid.recall` | 0.5058 | – |
| `sensitivity.alt_rule.hybrid.f1` | 0.3164 | – |
| `sensitivity.alt_rule.hybrid.false_reassurance_rate` | 0.4942 | – |
| `sensitivity.alt_rule.trace.precision` | 0.2404 | – |
| `sensitivity.alt_rule.trace.recall` | 0.5 | – |
| `sensitivity.alt_rule.trace.f1` | 0.3247 | – |
| `sensitivity.alt_rule.trace.false_reassurance_rate` | 0.5 | – |
| `sensitivity.alt_rule.selfcite.precision` | 0.2699 | – |
| `sensitivity.alt_rule.selfcite.recall` | 0.4798 | – |
| `sensitivity.alt_rule.selfcite.f1` | 0.3455 | – |
| `sensitivity.alt_rule.selfcite.false_reassurance_rate` | 0.5202 | – |
| `sensitivity.tau=0.1,k=3.hybrid.precision` | 0.5513 | – |
| `sensitivity.tau=0.1,k=3.hybrid.recall` | 0.4106 | – |
| `sensitivity.tau=0.1,k=3.hybrid.f1` | 0.4707 | – |
| `sensitivity.tau=0.1,k=3.hybrid.false_reassurance_rate` | 0.5894 | – |
| `sensitivity.tau=0.1,k=3.trace.precision` | 0.5589 | – |
| `sensitivity.tau=0.1,k=3.trace.recall` | 0.3941 | – |
| `sensitivity.tau=0.1,k=3.trace.f1` | 0.4622 | – |
| `sensitivity.tau=0.1,k=3.trace.false_reassurance_rate` | 0.6059 | – |
| `sensitivity.tau=0.1,k=3.selfcite.precision` | 0.5989 | – |
| `sensitivity.tau=0.1,k=3.selfcite.recall` | 0.361 | – |
| `sensitivity.tau=0.1,k=3.selfcite.f1` | 0.4504 | – |
| `sensitivity.tau=0.1,k=3.selfcite.false_reassurance_rate` | 0.639 | – |
| `sensitivity.tau=0.1,k=5.hybrid.precision` | 0.5575 | – |
| `sensitivity.tau=0.1,k=5.hybrid.recall` | 0.4199 | – |
| `sensitivity.tau=0.1,k=5.hybrid.f1` | 0.479 | – |
| `sensitivity.tau=0.1,k=5.hybrid.false_reassurance_rate` | 0.5801 | – |
| `sensitivity.tau=0.1,k=5.trace.precision` | 0.5725 | – |
| `sensitivity.tau=0.1,k=5.trace.recall` | 0.4082 | – |
| `sensitivity.tau=0.1,k=5.trace.f1` | 0.4766 | – |
| `sensitivity.tau=0.1,k=5.trace.false_reassurance_rate` | 0.5918 | – |
| `sensitivity.tau=0.1,k=5.selfcite.precision` | 0.6211 | – |
| `sensitivity.tau=0.1,k=5.selfcite.recall` | 0.3786 | – |
| `sensitivity.tau=0.1,k=5.selfcite.f1` | 0.4704 | – |
| `sensitivity.tau=0.1,k=5.selfcite.false_reassurance_rate` | 0.6214 | – |
| `sensitivity.tau=0.2,k=3.hybrid.precision` | 0.4735 | – |
| `sensitivity.tau=0.2,k=3.hybrid.recall` | 0.425 | – |
| `sensitivity.tau=0.2,k=3.hybrid.f1` | 0.448 | – |
| `sensitivity.tau=0.2,k=3.hybrid.false_reassurance_rate` | 0.575 | – |
| `sensitivity.tau=0.2,k=3.trace.precision` | 0.4804 | – |
| `sensitivity.tau=0.2,k=3.trace.recall` | 0.4082 | – |
| `sensitivity.tau=0.2,k=3.trace.f1` | 0.4414 | – |
| `sensitivity.tau=0.2,k=3.trace.false_reassurance_rate` | 0.5918 | – |
| `sensitivity.tau=0.2,k=3.selfcite.precision` | 0.5295 | – |
| `sensitivity.tau=0.2,k=3.selfcite.recall` | 0.3846 | – |
| `sensitivity.tau=0.2,k=3.selfcite.f1` | 0.4456 | – |
| `sensitivity.tau=0.2,k=3.selfcite.false_reassurance_rate` | 0.6154 | – |
| `sensitivity.tau=0.2,k=5.hybrid.precision` | 0.4629 | – |
| `sensitivity.tau=0.2,k=5.hybrid.recall` | 0.4591 | – |
| `sensitivity.tau=0.2,k=5.hybrid.f1` | 0.461 | – |
| `sensitivity.tau=0.2,k=5.hybrid.false_reassurance_rate` | 0.5409 | – |
| `sensitivity.tau=0.2,k=5.trace.precision` | 0.4756 | – |
| `sensitivity.tau=0.2,k=5.trace.recall` | 0.4465 | – |
| `sensitivity.tau=0.2,k=5.trace.f1` | 0.4606 | – |
| `sensitivity.tau=0.2,k=5.trace.false_reassurance_rate` | 0.5535 | – |
| `sensitivity.tau=0.2,k=5.selfcite.precision` | 0.53 | – |
| `sensitivity.tau=0.2,k=5.selfcite.recall` | 0.4254 | – |
| `sensitivity.tau=0.2,k=5.selfcite.f1` | 0.4719 | – |
| `sensitivity.tau=0.2,k=5.selfcite.false_reassurance_rate` | 0.5746 | – |
| `sensitivity.tau=0.3,k=3.hybrid.precision` | 0.4028 | – |
| `sensitivity.tau=0.3,k=3.hybrid.recall` | 0.4303 | – |
| `sensitivity.tau=0.3,k=3.hybrid.f1` | 0.4161 | – |
| `sensitivity.tau=0.3,k=3.hybrid.false_reassurance_rate` | 0.5697 | – |
| `sensitivity.tau=0.3,k=3.trace.precision` | 0.407 | – |
| `sensitivity.tau=0.3,k=3.trace.recall` | 0.4117 | – |
| `sensitivity.tau=0.3,k=3.trace.f1` | 0.4093 | – |
| `sensitivity.tau=0.3,k=3.trace.false_reassurance_rate` | 0.5883 | – |
| `sensitivity.tau=0.3,k=3.selfcite.precision` | 0.4576 | – |
| `sensitivity.tau=0.3,k=3.selfcite.recall` | 0.3957 | – |
| `sensitivity.tau=0.3,k=3.selfcite.f1` | 0.4244 | – |
| `sensitivity.tau=0.3,k=3.selfcite.false_reassurance_rate` | 0.6043 | – |
| `sensitivity.tau=0.3,k=5.hybrid.precision` | 0.3389 | – |
| `sensitivity.tau=0.3,k=5.hybrid.recall` | 0.5512 | – |
| `sensitivity.tau=0.3,k=5.hybrid.f1` | 0.4198 | – |
| `sensitivity.tau=0.3,k=5.hybrid.false_reassurance_rate` | 0.4488 | – |
| `sensitivity.tau=0.3,k=5.trace.precision` | 0.3498 | – |
| `sensitivity.tau=0.3,k=5.trace.recall` | 0.5386 | – |
| `sensitivity.tau=0.3,k=5.trace.f1` | 0.4241 | – |
| `sensitivity.tau=0.3,k=5.trace.false_reassurance_rate` | 0.4614 | – |
| `sensitivity.tau=0.3,k=5.selfcite.precision` | 0.3992 | – |
| `sensitivity.tau=0.3,k=5.selfcite.recall` | 0.5254 | – |
| `sensitivity.tau=0.3,k=5.selfcite.f1` | 0.4537 | – |
| `sensitivity.tau=0.3,k=5.selfcite.false_reassurance_rate` | 0.4746 | – |
| `sensitivity.tau=0.4,k=3.hybrid.precision` | 0.2479 | – |
| `sensitivity.tau=0.4,k=3.hybrid.recall` | 0.4947 | – |
| `sensitivity.tau=0.4,k=3.hybrid.f1` | 0.3303 | – |
| `sensitivity.tau=0.4,k=3.hybrid.false_reassurance_rate` | 0.5053 | – |
| `sensitivity.tau=0.4,k=3.trace.precision` | 0.2546 | – |
| `sensitivity.tau=0.4,k=3.trace.recall` | 0.481 | – |
| `sensitivity.tau=0.4,k=3.trace.f1` | 0.3329 | – |
| `sensitivity.tau=0.4,k=3.trace.false_reassurance_rate` | 0.519 | – |
| `sensitivity.tau=0.4,k=3.selfcite.precision` | 0.2908 | – |
| `sensitivity.tau=0.4,k=3.selfcite.recall` | 0.4697 | – |
| `sensitivity.tau=0.4,k=3.selfcite.f1` | 0.3592 | – |
| `sensitivity.tau=0.4,k=3.selfcite.false_reassurance_rate` | 0.5303 | – |
| `sensitivity.tau=0.4,k=5.hybrid.precision` | 0.28 | – |
| `sensitivity.tau=0.4,k=5.hybrid.recall` | 0.5501 | – |
| `sensitivity.tau=0.4,k=5.hybrid.f1` | 0.3711 | – |
| `sensitivity.tau=0.4,k=5.hybrid.false_reassurance_rate` | 0.4499 | – |
| `sensitivity.tau=0.4,k=5.trace.precision` | 0.2894 | – |
| `sensitivity.tau=0.4,k=5.trace.recall` | 0.5383 | – |
| `sensitivity.tau=0.4,k=5.trace.f1` | 0.3764 | – |
| `sensitivity.tau=0.4,k=5.trace.false_reassurance_rate` | 0.4617 | – |
| `sensitivity.tau=0.4,k=5.selfcite.precision` | 0.3288 | – |
| `sensitivity.tau=0.4,k=5.selfcite.recall` | 0.5227 | – |
| `sensitivity.tau=0.4,k=5.selfcite.f1` | 0.4036 | – |
| `sensitivity.tau=0.4,k=5.selfcite.false_reassurance_rate` | 0.4773 | – |
| `tau_alt_rule.Q1` | 0.3 | – |
| `tau_alt_rule.Q2` | 0.5 | – |
| `tau_alt_rule.Q3` | 0.3 | – |
| `tau_alt_rule.Q4` | 0.6 | – |
| `ledger_alt_rule.trace_certain.precision` | 0.2852 | 0.2253 – 0.3529 |
| `ledger_alt_rule.trace_certain.recall` | 0.4624 | 0.3989 – 0.535 |
| `ledger_alt_rule.trace_certain.f1` | 0.3528 | 0.3022 – 0.4057 |
| `ledger_alt_rule.trace_certain.false_reassurance_rate` | 0.5376 | 0.465 – 0.6011 |
| `ledger_alt_rule.trace_certain.answer_level_frr` | 0.575 | 0.4771 – 0.6713 |
| `ledger_alt_rule.trace_certain.counts.tp` | 1193 | – |
| `ledger_alt_rule.trace_certain.counts.fp` | 2990 | – |
| `ledger_alt_rule.trace_certain.counts.fn` | 1387 | – |
| `ledger_alt_rule.trace_certain.counts.answers` | 1000 | – |
| `ledger_alt_rule.trace_certain.counts.answers_with_used` | 440 | – |
| `ledger_alt_rule.trace.precision` | 0.2404 | 0.1871 – 0.2995 |
| `ledger_alt_rule.trace.recall` | 0.5 | 0.4282 – 0.5826 |
| `ledger_alt_rule.trace.f1` | 0.3247 | 0.2721 – 0.3811 |
| `ledger_alt_rule.trace.false_reassurance_rate` | 0.5 | 0.4174 – 0.5718 |
| `ledger_alt_rule.trace.answer_level_frr` | 0.5386 | 0.4366 – 0.633 |
| `ledger_alt_rule.trace.counts.tp` | 1290 | – |
| `ledger_alt_rule.trace.counts.fp` | 4076 | – |
| `ledger_alt_rule.trace.counts.fn` | 1290 | – |
| `ledger_alt_rule.trace.counts.answers` | 1000 | – |
| `ledger_alt_rule.trace.counts.answers_with_used` | 440 | – |
| `ledger_alt_rule.selfcite.precision` | 0.2699 | 0.2151 – 0.3317 |
| `ledger_alt_rule.selfcite.recall` | 0.4798 | 0.4133 – 0.5554 |
| `ledger_alt_rule.selfcite.f1` | 0.3455 | 0.2976 – 0.3979 |
| `ledger_alt_rule.selfcite.false_reassurance_rate` | 0.5202 | 0.4446 – 0.5867 |
| `ledger_alt_rule.selfcite.answer_level_frr` | 0.5545 | 0.4535 – 0.6536 |
| `ledger_alt_rule.selfcite.counts.tp` | 1238 | – |
| `ledger_alt_rule.selfcite.counts.fp` | 3349 | – |
| `ledger_alt_rule.selfcite.counts.fn` | 1342 | – |
| `ledger_alt_rule.selfcite.counts.answers` | 1000 | – |
| `ledger_alt_rule.selfcite.counts.answers_with_used` | 440 | – |
| `ledger_alt_rule.hybrid.precision` | 0.2302 | 0.1798 – 0.2858 |
| `ledger_alt_rule.hybrid.recall` | 0.5058 | 0.4327 – 0.589 |
| `ledger_alt_rule.hybrid.f1` | 0.3164 | 0.2651 – 0.3718 |
| `ledger_alt_rule.hybrid.false_reassurance_rate` | 0.4942 | 0.411 – 0.5673 |
| `ledger_alt_rule.hybrid.answer_level_frr` | 0.5386 | 0.4366 – 0.633 |
| `ledger_alt_rule.hybrid.counts.tp` | 1305 | – |
| `ledger_alt_rule.hybrid.counts.fp` | 4363 | – |
| `ledger_alt_rule.hybrid.counts.fn` | 1275 | – |
| `ledger_alt_rule.hybrid.counts.answers` | 1000 | – |
| `ledger_alt_rule.hybrid.counts.answers_with_used` | 440 | – |
| `ledger_alt_rule.hybrid_certain.precision` | 0.2839 | 0.2243 – 0.3523 |
| `ledger_alt_rule.hybrid_certain.recall` | 0.4721 | 0.4063 – 0.5477 |
| `ledger_alt_rule.hybrid_certain.f1` | 0.3546 | 0.3028 – 0.41 |
| `ledger_alt_rule.hybrid_certain.false_reassurance_rate` | 0.5279 | 0.4523 – 0.5937 |
| `ledger_alt_rule.hybrid_certain.answer_level_frr` | 0.5523 | 0.4525 – 0.6524 |
| `ledger_alt_rule.hybrid_certain.counts.tp` | 1218 | – |
| `ledger_alt_rule.hybrid_certain.counts.fp` | 3072 | – |
| `ledger_alt_rule.hybrid_certain.counts.fn` | 1362 | – |
| `ledger_alt_rule.hybrid_certain.counts.answers` | 1000 | – |
| `ledger_alt_rule.hybrid_certain.counts.answers_with_used` | 440 | – |
| `used_prevalence_alt_rule.Q1.mean_used_fields` | 3.06 | 2.08 – 4.12 |
| `used_prevalence_alt_rule.Q1.share_fields_used` | 0.1589 | 0.1062 – 0.216 |
| `used_prevalence_alt_rule.Q2.mean_used_fields` | 1.92 | 1.36 – 2.6 |
| `used_prevalence_alt_rule.Q2.share_fields_used` | 0.0997 | 0.07 – 0.1346 |
| `used_prevalence_alt_rule.Q3.mean_used_fields` | 4.44 | 3.2395 – 5.72 |
| `used_prevalence_alt_rule.Q3.share_fields_used` | 0.2305 | 0.1679 – 0.2969 |
| `used_prevalence_alt_rule.Q4.mean_used_fields` | 1.14 | 0.36 – 2.1605 |
| `used_prevalence_alt_rule.Q4.share_fields_used` | 0.0592 | 0.0192 – 0.1135 |
| `used_prevalence_alt_rule.all.mean_used_fields` | 2.64 | 2.2249 – 3.0851 |
| `used_prevalence_alt_rule.all.share_fields_used` | 0.1371 | 0.1145 – 0.1612 |

## cost

`cost.total_usd` = 11.3886 (all model calls logged in results/runlog.jsonl; written by `htl/report.py:cost_summary`).

