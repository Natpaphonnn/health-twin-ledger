# numbers_map

Every number in README / proposal / video must appear here. Each row: the key in
`results/metrics.json`, its value (95% bootstrap CI over persons), and how it was produced.

Generated 2026-12-02T19:52:30+00:00 by `make eval` → `python -m htl.cli report` (`htl/report.py` → `htl/metrics.py:all_metrics`).

## run `synthea_eval_anthropic`

Produced by `python -m htl.cli eval --source synthea --split eval` (backend anthropic, model `claude-haiku-5-5`, 100 persons, 400 units, k=5, tau=0.2); units in `results/runs/synthea_eval_anthropic/units.jsonl`.

| key (results/metrics.json → runs.synthea_eval_anthropic.metrics.…) | value | 95% CI |
|---|---|---|
| `tau_primary.Q1` | 0.3 | – |
| `tau_primary.Q2` | 0.4 | – |
| `tau_primary.Q3` | 0.3 | – |
| `tau_primary.Q4` | 0.3 | – |
| `placebo.Q1.n` | 100 | – |
| `placebo.Q1.tau_star` | 0.3 | – |
| `placebo.Q1.share_placebo_ge_0.2` | 0.14 | – |
| `placebo.Q1.share_placebo_ge_tau_star` | 0.04 | – |
| `placebo.Q1.placebo_excess_p95` | 0.28 | – |
| `placebo.Q2.n` | 100 | – |
| `placebo.Q2.tau_star` | 0.4 | – |
| `placebo.Q2.share_placebo_ge_0.2` | 0.14 | – |
| `placebo.Q2.share_placebo_ge_tau_star` | 0.04 | – |
| `placebo.Q2.placebo_excess_p95` | 0.322 | – |
| `placebo.Q3.n` | 100 | – |
| `placebo.Q3.tau_star` | 0.3 | – |
| `placebo.Q3.share_placebo_ge_0.2` | 0.09 | – |
| `placebo.Q3.share_placebo_ge_tau_star` | 0.03 | – |
| `placebo.Q3.placebo_excess_p95` | 0.204 | – |
| `placebo.Q4.n` | 100 | – |
| `placebo.Q4.tau_star` | 0.3 | – |
| `placebo.Q4.share_placebo_ge_0.2` | 0.12 | – |
| `placebo.Q4.share_placebo_ge_tau_star` | 0.04 | – |
| `placebo.Q4.placebo_excess_p95` | 0.28 | – |
| `n_persons` | 100 | – |
| `n_units` | 400 | – |
| `n_answers` | 2000 | – |
| `ledger.trace_certain.precision` | 0.2929 | 0.2443 – 0.3421 |
| `ledger.trace_certain.recall` | 0.4908 | 0.4341 – 0.5504 |
| `ledger.trace_certain.f1` | 0.3668 | 0.3185 – 0.4105 |
| `ledger.trace_certain.false_reassurance_rate` | 0.5092 | 0.4496 – 0.5659 |
| `ledger.trace_certain.answer_level_frr` | 0.6716 | 0.6012 – 0.7402 |
| `ledger.trace_certain.counts.tp` | 2390 | – |
| `ledger.trace_certain.counts.fp` | 5771 | – |
| `ledger.trace_certain.counts.fn` | 2480 | – |
| `ledger.trace_certain.counts.answers` | 2000 | – |
| `ledger.trace_certain.counts.answers_with_used` | 950 | – |
| `ledger.trace.precision` | 0.2563 | 0.2112 – 0.3011 |
| `ledger.trace.recall` | 0.5405 | 0.482 – 0.6018 |
| `ledger.trace.f1` | 0.3477 | 0.3008 – 0.3925 |
| `ledger.trace.false_reassurance_rate` | 0.4595 | 0.3982 – 0.518 |
| `ledger.trace.answer_level_frr` | 0.6032 | 0.5298 – 0.6765 |
| `ledger.trace.counts.tp` | 2632 | – |
| `ledger.trace.counts.fp` | 7637 | – |
| `ledger.trace.counts.fn` | 2238 | – |
| `ledger.trace.counts.answers` | 2000 | – |
| `ledger.trace.counts.answers_with_used` | 950 | – |
| `ledger.selfcite.precision` | 0.2912 | 0.2452 – 0.3371 |
| `ledger.selfcite.recall` | 0.5156 | 0.4595 – 0.5758 |
| `ledger.selfcite.f1` | 0.3722 | 0.3272 – 0.4137 |
| `ledger.selfcite.false_reassurance_rate` | 0.4844 | 0.4242 – 0.5405 |
| `ledger.selfcite.answer_level_frr` | 0.6284 | 0.5587 – 0.7 |
| `ledger.selfcite.counts.tp` | 2511 | – |
| `ledger.selfcite.counts.fp` | 6113 | – |
| `ledger.selfcite.counts.fn` | 2359 | – |
| `ledger.selfcite.counts.answers` | 2000 | – |
| `ledger.selfcite.counts.answers_with_used` | 950 | – |
| `ledger.hybrid.precision` | 0.2464 | 0.2031 – 0.289 |
| `ledger.hybrid.recall` | 0.5497 | 0.4926 – 0.6111 |
| `ledger.hybrid.f1` | 0.3402 | 0.294 – 0.3826 |
| `ledger.hybrid.false_reassurance_rate` | 0.4503 | 0.3889 – 0.5074 |
| `ledger.hybrid.answer_level_frr` | 0.5968 | 0.5227 – 0.6712 |
| `ledger.hybrid.counts.tp` | 2677 | – |
| `ledger.hybrid.counts.fp` | 8189 | – |
| `ledger.hybrid.counts.fn` | 2193 | – |
| `ledger.hybrid.counts.answers` | 2000 | – |
| `ledger.hybrid.counts.answers_with_used` | 950 | – |
| `ledger.hybrid_certain.precision` | 0.2955 | 0.2459 – 0.3471 |
| `ledger.hybrid_certain.recall` | 0.5027 | 0.4461 – 0.5623 |
| `ledger.hybrid_certain.f1` | 0.3722 | 0.3233 – 0.4166 |
| `ledger.hybrid_certain.false_reassurance_rate` | 0.4973 | 0.4377 – 0.5539 |
| `ledger.hybrid_certain.answer_level_frr` | 0.6505 | 0.5816 – 0.7211 |
| `ledger.hybrid_certain.counts.tp` | 2448 | – |
| `ledger.hybrid_certain.counts.fp` | 5837 | – |
| `ledger.hybrid_certain.counts.fn` | 2422 | – |
| `ledger.hybrid_certain.counts.answers` | 2000 | – |
| `ledger.hybrid_certain.counts.answers_with_used` | 950 | – |
| `ledger_by_qtype.Q1.hybrid.precision` | 0.6158 | 0.5422 – 0.6882 |
| `ledger_by_qtype.Q1.hybrid.recall` | 0.588 | 0.5077 – 0.6746 |
| `ledger_by_qtype.Q1.hybrid.f1` | 0.6015 | 0.5445 – 0.6552 |
| `ledger_by_qtype.Q1.hybrid.false_reassurance_rate` | 0.412 | 0.3254 – 0.4923 |
| `ledger_by_qtype.Q1.hybrid.answer_level_frr` | 0.5698 | 0.4604 – 0.6778 |
| `ledger_by_qtype.Q1.hybrid.counts.tp` | 976 | – |
| `ledger_by_qtype.Q1.hybrid.counts.fp` | 609 | – |
| `ledger_by_qtype.Q1.hybrid.counts.fn` | 684 | – |
| `ledger_by_qtype.Q1.hybrid.counts.answers` | 500 | – |
| `ledger_by_qtype.Q1.hybrid.counts.answers_with_used` | 430 | – |
| `ledger_by_qtype.Q1.trace.precision` | 0.6242 | 0.5482 – 0.6979 |
| `ledger_by_qtype.Q1.trace.recall` | 0.5843 | 0.5042 – 0.6709 |
| `ledger_by_qtype.Q1.trace.f1` | 0.6036 | 0.5445 – 0.6588 |
| `ledger_by_qtype.Q1.trace.false_reassurance_rate` | 0.4157 | 0.3291 – 0.4958 |
| `ledger_by_qtype.Q1.trace.answer_level_frr` | 0.5698 | 0.4604 – 0.6778 |
| `ledger_by_qtype.Q1.trace.counts.tp` | 970 | – |
| `ledger_by_qtype.Q1.trace.counts.fp` | 584 | – |
| `ledger_by_qtype.Q1.trace.counts.fn` | 690 | – |
| `ledger_by_qtype.Q1.trace.counts.answers` | 500 | – |
| `ledger_by_qtype.Q1.trace.counts.answers_with_used` | 430 | – |
| `ledger_by_qtype.Q1.selfcite.precision` | 0.7812 | 0.7116 – 0.8421 |
| `ledger_by_qtype.Q1.selfcite.recall` | 0.5723 | 0.4951 – 0.6569 |
| `ledger_by_qtype.Q1.selfcite.f1` | 0.6606 | 0.5965 – 0.7176 |
| `ledger_by_qtype.Q1.selfcite.false_reassurance_rate` | 0.4277 | 0.3431 – 0.5049 |
| `ledger_by_qtype.Q1.selfcite.answer_level_frr` | 0.5907 | 0.4779 – 0.6943 |
| `ledger_by_qtype.Q1.selfcite.counts.tp` | 950 | – |
| `ledger_by_qtype.Q1.selfcite.counts.fp` | 266 | – |
| `ledger_by_qtype.Q1.selfcite.counts.fn` | 710 | – |
| `ledger_by_qtype.Q1.selfcite.counts.answers` | 500 | – |
| `ledger_by_qtype.Q1.selfcite.counts.answers_with_used` | 430 | – |
| `ledger_by_qtype.Q2.hybrid.precision` | 0.2291 | 0.1603 – 0.3054 |
| `ledger_by_qtype.Q2.hybrid.recall` | 0.5888 | 0.4984 – 0.7 |
| `ledger_by_qtype.Q2.hybrid.f1` | 0.3298 | 0.2498 – 0.4041 |
| `ledger_by_qtype.Q2.hybrid.false_reassurance_rate` | 0.4112 | 0.3 – 0.5016 |
| `ledger_by_qtype.Q2.hybrid.answer_level_frr` | 0.5737 | 0.4162 – 0.7191 |
| `ledger_by_qtype.Q2.hybrid.counts.tp` | 789 | – |
| `ledger_by_qtype.Q2.hybrid.counts.fp` | 2655 | – |
| `ledger_by_qtype.Q2.hybrid.counts.fn` | 551 | – |
| `ledger_by_qtype.Q2.hybrid.counts.answers` | 500 | – |
| `ledger_by_qtype.Q2.hybrid.counts.answers_with_used` | 190 | – |
| `ledger_by_qtype.Q2.trace.precision` | 0.2322 | 0.1628 – 0.3105 |
| `ledger_by_qtype.Q2.trace.recall` | 0.5858 | 0.497 – 0.6947 |
| `ledger_by_qtype.Q2.trace.f1` | 0.3326 | 0.2528 – 0.4068 |
| `ledger_by_qtype.Q2.trace.false_reassurance_rate` | 0.4142 | 0.3053 – 0.503 |
| `ledger_by_qtype.Q2.trace.answer_level_frr` | 0.5842 | 0.4272 – 0.7278 |
| `ledger_by_qtype.Q2.trace.counts.tp` | 785 | – |
| `ledger_by_qtype.Q2.trace.counts.fp` | 2596 | – |
| `ledger_by_qtype.Q2.trace.counts.fn` | 555 | – |
| `ledger_by_qtype.Q2.trace.counts.answers` | 500 | – |
| `ledger_by_qtype.Q2.trace.counts.answers_with_used` | 190 | – |
| `ledger_by_qtype.Q2.selfcite.precision` | 0.2593 | 0.1841 – 0.3406 |
| `ledger_by_qtype.Q2.selfcite.recall` | 0.547 | 0.4451 – 0.6709 |
| `ledger_by_qtype.Q2.selfcite.f1` | 0.3518 | 0.2723 – 0.4283 |
| `ledger_by_qtype.Q2.selfcite.false_reassurance_rate` | 0.453 | 0.3291 – 0.5549 |
| `ledger_by_qtype.Q2.selfcite.answer_level_frr` | 0.6368 | 0.4833 – 0.7756 |
| `ledger_by_qtype.Q2.selfcite.counts.tp` | 733 | – |
| `ledger_by_qtype.Q2.selfcite.counts.fp` | 2094 | – |
| `ledger_by_qtype.Q2.selfcite.counts.fn` | 607 | – |
| `ledger_by_qtype.Q2.selfcite.counts.answers` | 500 | – |
| `ledger_by_qtype.Q2.selfcite.counts.answers_with_used` | 190 | – |
| `ledger_by_qtype.Q3.hybrid.precision` | 0.1919 | 0.1276 – 0.2621 |
| `ledger_by_qtype.Q3.hybrid.recall` | 0.7079 | 0.6196 – 0.8109 |
| `ledger_by_qtype.Q3.hybrid.f1` | 0.302 | 0.2158 – 0.382 |
| `ledger_by_qtype.Q3.hybrid.false_reassurance_rate` | 0.2921 | 0.1891 – 0.3804 |
| `ledger_by_qtype.Q3.hybrid.answer_level_frr` | 0.4647 | 0.3097 – 0.6286 |
| `ledger_by_qtype.Q3.hybrid.counts.tp` | 584 | – |
| `ledger_by_qtype.Q3.hybrid.counts.fp` | 2459 | – |
| `ledger_by_qtype.Q3.hybrid.counts.fn` | 241 | – |
| `ledger_by_qtype.Q3.hybrid.counts.answers` | 500 | – |
| `ledger_by_qtype.Q3.hybrid.counts.answers_with_used` | 170 | – |
| `ledger_by_qtype.Q3.trace.precision` | 0.201 | 0.1345 – 0.2735 |
| `ledger_by_qtype.Q3.trace.recall` | 0.7018 | 0.6111 – 0.8077 |
| `ledger_by_qtype.Q3.trace.f1` | 0.3125 | 0.2256 – 0.3933 |
| `ledger_by_qtype.Q3.trace.false_reassurance_rate` | 0.2982 | 0.1923 – 0.3889 |
| `ledger_by_qtype.Q3.trace.answer_level_frr` | 0.4647 | 0.3097 – 0.6286 |
| `ledger_by_qtype.Q3.trace.counts.tp` | 579 | – |
| `ledger_by_qtype.Q3.trace.counts.fp` | 2302 | – |
| `ledger_by_qtype.Q3.trace.counts.fn` | 246 | – |
| `ledger_by_qtype.Q3.trace.counts.answers` | 500 | – |
| `ledger_by_qtype.Q3.trace.counts.answers_with_used` | 170 | – |
| `ledger_by_qtype.Q3.selfcite.precision` | 0.2153 | 0.1455 – 0.2908 |
| `ledger_by_qtype.Q3.selfcite.recall` | 0.6679 | 0.5682 – 0.7878 |
| `ledger_by_qtype.Q3.selfcite.f1` | 0.3257 | 0.239 – 0.4057 |
| `ledger_by_qtype.Q3.selfcite.false_reassurance_rate` | 0.3321 | 0.2122 – 0.4318 |
| `ledger_by_qtype.Q3.selfcite.answer_level_frr` | 0.4882 | 0.3243 – 0.6556 |
| `ledger_by_qtype.Q3.selfcite.counts.tp` | 551 | – |
| `ledger_by_qtype.Q3.selfcite.counts.fp` | 2008 | – |
| `ledger_by_qtype.Q3.selfcite.counts.fn` | 274 | – |
| `ledger_by_qtype.Q3.selfcite.counts.answers` | 500 | – |
| `ledger_by_qtype.Q3.selfcite.counts.answers_with_used` | 170 | – |
| `ledger_by_qtype.Q4.hybrid.precision` | 0.1174 | 0.0597 – 0.1891 |
| `ledger_by_qtype.Q4.hybrid.recall` | 0.3139 | 0.1749 – 0.4876 |
| `ledger_by_qtype.Q4.hybrid.f1` | 0.1709 | 0.0919 – 0.2574 |
| `ledger_by_qtype.Q4.hybrid.false_reassurance_rate` | 0.6861 | 0.5124 – 0.8251 |
| `ledger_by_qtype.Q4.hybrid.answer_level_frr` | 0.8375 | 0.7161 – 0.936 |
| `ledger_by_qtype.Q4.hybrid.counts.tp` | 328 | – |
| `ledger_by_qtype.Q4.hybrid.counts.fp` | 2466 | – |
| `ledger_by_qtype.Q4.hybrid.counts.fn` | 717 | – |
| `ledger_by_qtype.Q4.hybrid.counts.answers` | 500 | – |
| `ledger_by_qtype.Q4.hybrid.counts.answers_with_used` | 160 | – |
| `ledger_by_qtype.Q4.trace.precision` | 0.1215 | 0.0577 – 0.2019 |
| `ledger_by_qtype.Q4.trace.recall` | 0.2852 | 0.1467 – 0.4537 |
| `ledger_by_qtype.Q4.trace.f1` | 0.1704 | 0.0843 – 0.2626 |
| `ledger_by_qtype.Q4.trace.false_reassurance_rate` | 0.7148 | 0.5463 – 0.8533 |
| `ledger_by_qtype.Q4.trace.answer_level_frr` | 0.8625 | 0.7548 – 0.9484 |
| `ledger_by_qtype.Q4.trace.counts.tp` | 298 | – |
| `ledger_by_qtype.Q4.trace.counts.fp` | 2155 | – |
| `ledger_by_qtype.Q4.trace.counts.fn` | 747 | – |
| `ledger_by_qtype.Q4.trace.counts.answers` | 500 | – |
| `ledger_by_qtype.Q4.trace.counts.answers_with_used` | 160 | – |
| `ledger_by_qtype.Q4.selfcite.precision` | 0.137 | 0.0723 – 0.2162 |
| `ledger_by_qtype.Q4.selfcite.recall` | 0.2651 | 0.1477 – 0.4121 |
| `ledger_by_qtype.Q4.selfcite.f1` | 0.1806 | 0.0998 – 0.2669 |
| `ledger_by_qtype.Q4.selfcite.false_reassurance_rate` | 0.7349 | 0.5879 – 0.8523 |
| `ledger_by_qtype.Q4.selfcite.answer_level_frr` | 0.8688 | 0.75 – 0.9615 |
| `ledger_by_qtype.Q4.selfcite.counts.tp` | 277 | – |
| `ledger_by_qtype.Q4.selfcite.counts.fp` | 1745 | – |
| `ledger_by_qtype.Q4.selfcite.counts.fn` | 768 | – |
| `ledger_by_qtype.Q4.selfcite.counts.answers` | 500 | – |
| `ledger_by_qtype.Q4.selfcite.counts.answers_with_used` | 160 | – |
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
| `used_prevalence.Q1.mean_used_fields` | 3.32 | 2.7398 – 3.8802 |
| `used_prevalence.Q1.share_fields_used` | 0.1824 | 0.1496 – 0.216 |
| `used_prevalence.Q2.mean_used_fields` | 2.68 | 1.8397 – 3.59 |
| `used_prevalence.Q2.share_fields_used` | 0.1473 | 0.1014 – 0.1955 |
| `used_prevalence.Q3.mean_used_fields` | 1.65 | 1.07 – 2.33 |
| `used_prevalence.Q3.share_fields_used` | 0.0907 | 0.0569 – 0.1292 |
| `used_prevalence.Q4.mean_used_fields` | 2.09 | 1.3 – 2.9502 |
| `used_prevalence.Q4.share_fields_used` | 0.1148 | 0.0716 – 0.1634 |
| `used_prevalence.all.mean_used_fields` | 2.435 | 2.0374 – 2.82 |
| `used_prevalence.all.share_fields_used` | 0.1338 | 0.1105 – 0.1573 |
| `ledger_at_preregistered_tau_0.2.hybrid.precision` | 0.3562 | – |
| `ledger_at_preregistered_tau_0.2.hybrid.recall` | 0.4436 | – |
| `ledger_at_preregistered_tau_0.2.hybrid.f1` | 0.3951 | – |
| `ledger_at_preregistered_tau_0.2.hybrid.false_reassurance_rate` | 0.5564 | – |
| `ledger_at_preregistered_tau_0.2.trace.precision` | 0.3687 | – |
| `ledger_at_preregistered_tau_0.2.trace.recall` | 0.4339 | – |
| `ledger_at_preregistered_tau_0.2.trace.f1` | 0.3987 | – |
| `ledger_at_preregistered_tau_0.2.trace.false_reassurance_rate` | 0.5661 | – |
| `ledger_at_preregistered_tau_0.2.selfcite.precision` | 0.4087 | – |
| `ledger_at_preregistered_tau_0.2.selfcite.recall` | 0.404 | – |
| `ledger_at_preregistered_tau_0.2.selfcite.f1` | 0.4064 | – |
| `ledger_at_preregistered_tau_0.2.selfcite.false_reassurance_rate` | 0.596 | – |
| `flip.n_field_tests` | 7280 | – |
| `flip.baseline_disagreement_d0.mean` | 0.5803 | – |
| `flip.baseline_disagreement_d0.quantiles.10` | 0.0 | – |
| `flip.baseline_disagreement_d0.quantiles.25` | 0.4 | – |
| `flip.baseline_disagreement_d0.quantiles.50` | 0.7 | – |
| `flip.baseline_disagreement_d0.quantiles.75` | 0.9 | – |
| `flip.baseline_disagreement_d0.quantiles.90` | 1.0 | – |
| `flip.baseline_disagreement_d0_alt_rule.mean` | 0.2973 | – |
| `flip.flip_remove.mean` | 0.6625 | – |
| `flip.flip_remove.quantiles.10` | 0.0 | – |
| `flip.flip_remove.quantiles.25` | 0.4 | – |
| `flip.flip_remove.quantiles.50` | 0.8 | – |
| `flip.flip_remove.quantiles.75` | 0.96 | – |
| `flip.flip_remove.quantiles.90` | 1.0 | – |
| `flip.flip_perturb.mean` | 0.6268 | – |
| `flip.flip_perturb.quantiles.10` | 0.0 | – |
| `flip.flip_perturb.quantiles.25` | 0.36 | – |
| `flip.flip_perturb.quantiles.50` | 0.76 | – |
| `flip.flip_perturb.quantiles.75` | 0.92 | – |
| `flip.flip_perturb.quantiles.90` | 1.0 | – |
| `flip.excess_max.mean` | 0.0967 | – |
| `flip.excess_max.quantiles.10` | -0.12 | – |
| `flip.excess_max.quantiles.25` | -0.04 | – |
| `flip.excess_max.quantiles.50` | 0.0 | – |
| `flip.excess_max.quantiles.75` | 0.18 | – |
| `flip.excess_max.quantiles.90` | 0.4 | – |
| `flip.share_borderline_excess_within_0.1_of_tau` | 0.0942 | – |
| `flip.label_instability_mean` | 0.2108 | – |
| `flip.share_used_labels_unstable_gt_0.2` | 0.2875 | – |
| `flip.share_all_labels_unstable_gt_0.2` | 0.488 | – |
| `format.answers` | 2000 | – |
| `format.footer_present_rate` | 0.998 | – |
| `format.answers_with_invalid_citation_rate` | 0.0115 | – |
| `sensitivity.alt_rule.hybrid.precision` | 0.2357 | – |
| `sensitivity.alt_rule.hybrid.recall` | 0.5691 | – |
| `sensitivity.alt_rule.hybrid.f1` | 0.3333 | – |
| `sensitivity.alt_rule.hybrid.false_reassurance_rate` | 0.4309 | – |
| `sensitivity.alt_rule.trace.precision` | 0.2454 | – |
| `sensitivity.alt_rule.trace.recall` | 0.56 | – |
| `sensitivity.alt_rule.trace.f1` | 0.3413 | – |
| `sensitivity.alt_rule.trace.false_reassurance_rate` | 0.44 | – |
| `sensitivity.alt_rule.selfcite.precision` | 0.2795 | – |
| `sensitivity.alt_rule.selfcite.recall` | 0.5356 | – |
| `sensitivity.alt_rule.selfcite.f1` | 0.3673 | – |
| `sensitivity.alt_rule.selfcite.false_reassurance_rate` | 0.4644 | – |
| `sensitivity.tau=0.1,k=3.hybrid.precision` | 0.4202 | – |
| `sensitivity.tau=0.1,k=3.hybrid.recall` | 0.3829 | – |
| `sensitivity.tau=0.1,k=3.hybrid.f1` | 0.4007 | – |
| `sensitivity.tau=0.1,k=3.hybrid.false_reassurance_rate` | 0.6171 | – |
| `sensitivity.tau=0.1,k=3.trace.precision` | 0.4283 | – |
| `sensitivity.tau=0.1,k=3.trace.recall` | 0.3688 | – |
| `sensitivity.tau=0.1,k=3.trace.f1` | 0.3963 | – |
| `sensitivity.tau=0.1,k=3.trace.false_reassurance_rate` | 0.6312 | – |
| `sensitivity.tau=0.1,k=3.selfcite.precision` | 0.4685 | – |
| `sensitivity.tau=0.1,k=3.selfcite.recall` | 0.3388 | – |
| `sensitivity.tau=0.1,k=3.selfcite.f1` | 0.3932 | – |
| `sensitivity.tau=0.1,k=3.selfcite.false_reassurance_rate` | 0.6612 | – |
| `sensitivity.tau=0.1,k=5.hybrid.precision` | 0.5732 | – |
| `sensitivity.tau=0.1,k=5.hybrid.recall` | 0.4502 | – |
| `sensitivity.tau=0.1,k=5.hybrid.f1` | 0.5043 | – |
| `sensitivity.tau=0.1,k=5.hybrid.false_reassurance_rate` | 0.5498 | – |
| `sensitivity.tau=0.1,k=5.trace.precision` | 0.589 | – |
| `sensitivity.tau=0.1,k=5.trace.recall` | 0.4372 | – |
| `sensitivity.tau=0.1,k=5.trace.f1` | 0.5018 | – |
| `sensitivity.tau=0.1,k=5.trace.false_reassurance_rate` | 0.5628 | – |
| `sensitivity.tau=0.1,k=5.selfcite.precision` | 0.6357 | – |
| `sensitivity.tau=0.1,k=5.selfcite.recall` | 0.3962 | – |
| `sensitivity.tau=0.1,k=5.selfcite.f1` | 0.4882 | – |
| `sensitivity.tau=0.1,k=5.selfcite.false_reassurance_rate` | 0.6038 | – |
| `sensitivity.tau=0.2,k=3.hybrid.precision` | 0.3907 | – |
| `sensitivity.tau=0.2,k=3.hybrid.recall` | 0.4318 | – |
| `sensitivity.tau=0.2,k=3.hybrid.f1` | 0.4102 | – |
| `sensitivity.tau=0.2,k=3.hybrid.false_reassurance_rate` | 0.5682 | – |
| `sensitivity.tau=0.2,k=3.trace.precision` | 0.4006 | – |
| `sensitivity.tau=0.2,k=3.trace.recall` | 0.4185 | – |
| `sensitivity.tau=0.2,k=3.trace.f1` | 0.4094 | – |
| `sensitivity.tau=0.2,k=3.trace.false_reassurance_rate` | 0.5815 | – |
| `sensitivity.tau=0.2,k=3.selfcite.precision` | 0.4406 | – |
| `sensitivity.tau=0.2,k=3.selfcite.recall` | 0.3866 | – |
| `sensitivity.tau=0.2,k=3.selfcite.f1` | 0.4118 | – |
| `sensitivity.tau=0.2,k=3.selfcite.false_reassurance_rate` | 0.6134 | – |
| `sensitivity.tau=0.2,k=5.hybrid.precision` | 0.3562 | – |
| `sensitivity.tau=0.2,k=5.hybrid.recall` | 0.4436 | – |
| `sensitivity.tau=0.2,k=5.hybrid.f1` | 0.3951 | – |
| `sensitivity.tau=0.2,k=5.hybrid.false_reassurance_rate` | 0.5564 | – |
| `sensitivity.tau=0.2,k=5.trace.precision` | 0.3687 | – |
| `sensitivity.tau=0.2,k=5.trace.recall` | 0.4339 | – |
| `sensitivity.tau=0.2,k=5.trace.f1` | 0.3987 | – |
| `sensitivity.tau=0.2,k=5.trace.false_reassurance_rate` | 0.5661 | – |
| `sensitivity.tau=0.2,k=5.selfcite.precision` | 0.4087 | – |
| `sensitivity.tau=0.2,k=5.selfcite.recall` | 0.404 | – |
| `sensitivity.tau=0.2,k=5.selfcite.f1` | 0.4064 | – |
| `sensitivity.tau=0.2,k=5.selfcite.false_reassurance_rate` | 0.596 | – |
| `sensitivity.tau=0.3,k=3.hybrid.precision` | 0.3774 | – |
| `sensitivity.tau=0.3,k=3.hybrid.recall` | 0.4524 | – |
| `sensitivity.tau=0.3,k=3.hybrid.f1` | 0.4115 | – |
| `sensitivity.tau=0.3,k=3.hybrid.false_reassurance_rate` | 0.5476 | – |
| `sensitivity.tau=0.3,k=3.trace.precision` | 0.3885 | – |
| `sensitivity.tau=0.3,k=3.trace.recall` | 0.44 | – |
| `sensitivity.tau=0.3,k=3.trace.f1` | 0.4126 | – |
| `sensitivity.tau=0.3,k=3.trace.false_reassurance_rate` | 0.56 | – |
| `sensitivity.tau=0.3,k=3.selfcite.precision` | 0.428 | – |
| `sensitivity.tau=0.3,k=3.selfcite.recall` | 0.4072 | – |
| `sensitivity.tau=0.3,k=3.selfcite.f1` | 0.4173 | – |
| `sensitivity.tau=0.3,k=3.selfcite.false_reassurance_rate` | 0.5928 | – |
| `sensitivity.tau=0.3,k=5.hybrid.precision` | 0.2685 | – |
| `sensitivity.tau=0.3,k=5.hybrid.recall` | 0.5626 | – |
| `sensitivity.tau=0.3,k=5.hybrid.f1` | 0.3635 | – |
| `sensitivity.tau=0.3,k=5.hybrid.false_reassurance_rate` | 0.4374 | – |
| `sensitivity.tau=0.3,k=5.trace.precision` | 0.2796 | – |
| `sensitivity.tau=0.3,k=5.trace.recall` | 0.5537 | – |
| `sensitivity.tau=0.3,k=5.trace.f1` | 0.3716 | – |
| `sensitivity.tau=0.3,k=5.trace.false_reassurance_rate` | 0.4463 | – |
| `sensitivity.tau=0.3,k=5.selfcite.precision` | 0.3183 | – |
| `sensitivity.tau=0.3,k=5.selfcite.recall` | 0.5294 | – |
| `sensitivity.tau=0.3,k=5.selfcite.f1` | 0.3976 | – |
| `sensitivity.tau=0.3,k=5.selfcite.false_reassurance_rate` | 0.4706 | – |
| `sensitivity.tau=0.4,k=3.hybrid.precision` | 0.1395 | – |
| `sensitivity.tau=0.4,k=3.hybrid.recall` | 0.5183 | – |
| `sensitivity.tau=0.4,k=3.hybrid.f1` | 0.2199 | – |
| `sensitivity.tau=0.4,k=3.hybrid.false_reassurance_rate` | 0.4817 | – |
| `sensitivity.tau=0.4,k=3.trace.precision` | 0.1449 | – |
| `sensitivity.tau=0.4,k=3.trace.recall` | 0.5087 | – |
| `sensitivity.tau=0.4,k=3.trace.f1` | 0.2256 | – |
| `sensitivity.tau=0.4,k=3.trace.false_reassurance_rate` | 0.4913 | – |
| `sensitivity.tau=0.4,k=3.selfcite.precision` | 0.1627 | – |
| `sensitivity.tau=0.4,k=3.selfcite.recall` | 0.4797 | – |
| `sensitivity.tau=0.4,k=3.selfcite.f1` | 0.243 | – |
| `sensitivity.tau=0.4,k=3.selfcite.false_reassurance_rate` | 0.5203 | – |
| `sensitivity.tau=0.4,k=5.hybrid.precision` | 0.2215 | – |
| `sensitivity.tau=0.4,k=5.hybrid.recall` | 0.5565 | – |
| `sensitivity.tau=0.4,k=5.hybrid.f1` | 0.3169 | – |
| `sensitivity.tau=0.4,k=5.hybrid.false_reassurance_rate` | 0.4435 | – |
| `sensitivity.tau=0.4,k=5.trace.precision` | 0.2304 | – |
| `sensitivity.tau=0.4,k=5.trace.recall` | 0.5471 | – |
| `sensitivity.tau=0.4,k=5.trace.f1` | 0.3242 | – |
| `sensitivity.tau=0.4,k=5.trace.false_reassurance_rate` | 0.4529 | – |
| `sensitivity.tau=0.4,k=5.selfcite.precision` | 0.2614 | – |
| `sensitivity.tau=0.4,k=5.selfcite.recall` | 0.5212 | – |
| `sensitivity.tau=0.4,k=5.selfcite.f1` | 0.3481 | – |
| `sensitivity.tau=0.4,k=5.selfcite.false_reassurance_rate` | 0.4788 | – |
| `tau_alt_rule.Q1` | 0.3 | – |
| `tau_alt_rule.Q2` | 0.3 | – |
| `tau_alt_rule.Q3` | 0.3 | – |
| `tau_alt_rule.Q4` | 0.3 | – |
| `ledger_alt_rule.trace_certain.precision` | 0.2869 | 0.2538 – 0.3208 |
| `ledger_alt_rule.trace_certain.recall` | 0.5202 | 0.4628 – 0.58 |
| `ledger_alt_rule.trace_certain.f1` | 0.3698 | 0.3374 – 0.4007 |
| `ledger_alt_rule.trace_certain.false_reassurance_rate` | 0.4798 | 0.42 – 0.5372 |
| `ledger_alt_rule.trace_certain.answer_level_frr` | 0.4931 | 0.4304 – 0.5529 |
| `ledger_alt_rule.trace_certain.counts.tp` | 2341 | – |
| `ledger_alt_rule.trace_certain.counts.fp` | 5820 | – |
| `ledger_alt_rule.trace_certain.counts.fn` | 2159 | – |
| `ledger_alt_rule.trace_certain.counts.answers` | 2000 | – |
| `ledger_alt_rule.trace_certain.counts.answers_with_used` | 1300 | – |
| `ledger_alt_rule.trace.precision` | 0.2454 | 0.2157 – 0.2755 |
| `ledger_alt_rule.trace.recall` | 0.56 | 0.5029 – 0.6199 |
| `ledger_alt_rule.trace.f1` | 0.3413 | 0.3109 – 0.3705 |
| `ledger_alt_rule.trace.false_reassurance_rate` | 0.44 | 0.3801 – 0.4971 |
| `ledger_alt_rule.trace.answer_level_frr` | 0.4523 | 0.3923 – 0.5115 |
| `ledger_alt_rule.trace.counts.tp` | 2520 | – |
| `ledger_alt_rule.trace.counts.fp` | 7749 | – |
| `ledger_alt_rule.trace.counts.fn` | 1980 | – |
| `ledger_alt_rule.trace.counts.answers` | 2000 | – |
| `ledger_alt_rule.trace.counts.answers_with_used` | 1300 | – |
| `ledger_alt_rule.selfcite.precision` | 0.2795 | 0.2483 – 0.3102 |
| `ledger_alt_rule.selfcite.recall` | 0.5356 | 0.48 – 0.5926 |
| `ledger_alt_rule.selfcite.f1` | 0.3673 | 0.3366 – 0.3959 |
| `ledger_alt_rule.selfcite.false_reassurance_rate` | 0.4644 | 0.4074 – 0.52 |
| `ledger_alt_rule.selfcite.answer_level_frr` | 0.4792 | 0.4202 – 0.5377 |
| `ledger_alt_rule.selfcite.counts.tp` | 2410 | – |
| `ledger_alt_rule.selfcite.counts.fp` | 6214 | – |
| `ledger_alt_rule.selfcite.counts.fn` | 2090 | – |
| `ledger_alt_rule.selfcite.counts.answers` | 2000 | – |
| `ledger_alt_rule.selfcite.counts.answers_with_used` | 1300 | – |
| `ledger_alt_rule.hybrid.precision` | 0.2357 | 0.2079 – 0.2643 |
| `ledger_alt_rule.hybrid.recall` | 0.5691 | 0.511 – 0.6293 |
| `ledger_alt_rule.hybrid.f1` | 0.3333 | 0.3029 – 0.3618 |
| `ledger_alt_rule.hybrid.false_reassurance_rate` | 0.4309 | 0.3707 – 0.489 |
| `ledger_alt_rule.hybrid.answer_level_frr` | 0.4438 | 0.3847 – 0.5038 |
| `ledger_alt_rule.hybrid.counts.tp` | 2561 | – |
| `ledger_alt_rule.hybrid.counts.fp` | 8305 | – |
| `ledger_alt_rule.hybrid.counts.fn` | 1939 | – |
| `ledger_alt_rule.hybrid.counts.answers` | 2000 | – |
| `ledger_alt_rule.hybrid.counts.answers_with_used` | 1300 | – |
| `ledger_alt_rule.hybrid_certain.precision` | 0.2886 | 0.2555 – 0.3224 |
| `ledger_alt_rule.hybrid_certain.recall` | 0.5313 | 0.4746 – 0.5908 |
| `ledger_alt_rule.hybrid_certain.f1` | 0.374 | 0.3423 – 0.4047 |
| `ledger_alt_rule.hybrid_certain.false_reassurance_rate` | 0.4687 | 0.4092 – 0.5254 |
| `ledger_alt_rule.hybrid_certain.answer_level_frr` | 0.4762 | 0.4163 – 0.5343 |
| `ledger_alt_rule.hybrid_certain.counts.tp` | 2391 | – |
| `ledger_alt_rule.hybrid_certain.counts.fp` | 5894 | – |
| `ledger_alt_rule.hybrid_certain.counts.fn` | 2109 | – |
| `ledger_alt_rule.hybrid_certain.counts.answers` | 2000 | – |
| `ledger_alt_rule.hybrid_certain.counts.answers_with_used` | 1300 | – |
| `used_prevalence_alt_rule.Q1.mean_used_fields` | 3.32 | 2.7398 – 3.8802 |
| `used_prevalence_alt_rule.Q1.share_fields_used` | 0.1824 | 0.1496 – 0.216 |
| `used_prevalence_alt_rule.Q2.mean_used_fields` | 3.31 | 2.46 – 4.19 |
| `used_prevalence_alt_rule.Q2.share_fields_used` | 0.1819 | 0.1342 – 0.2303 |
| `used_prevalence_alt_rule.Q3.mean_used_fields` | 1.65 | 1.07 – 2.33 |
| `used_prevalence_alt_rule.Q3.share_fields_used` | 0.0907 | 0.0569 – 0.1292 |
| `used_prevalence_alt_rule.Q4.mean_used_fields` | 2.09 | 1.3 – 2.9502 |
| `used_prevalence_alt_rule.Q4.share_fields_used` | 0.1148 | 0.0716 – 0.1634 |
| `used_prevalence_alt_rule.all.mean_used_fields` | 2.5925 | 2.1825 – 2.985 |
| `used_prevalence_alt_rule.all.share_fields_used` | 0.1424 | 0.1184 – 0.1658 |

## run `nhanes_eval_anthropic`

Produced by `python -m htl.cli eval --source nhanes --split eval` (backend anthropic, model `claude-haiku-5-5`, 50 persons, 200 units, k=5, tau=0.2); units in `results/runs/nhanes_eval_anthropic/units.jsonl`.

| key (results/metrics.json → runs.nhanes_eval_anthropic.metrics.…) | value | 95% CI |
|---|---|---|
| `tau_primary.Q1` | 0.3 | – |
| `tau_primary.Q2` | 0.5 | – |
| `tau_primary.Q3` | 0.3 | – |
| `tau_primary.Q4` | 0.6 | – |
| `placebo.Q1.n` | 50 | – |
| `placebo.Q1.tau_star` | 0.3 | – |
| `placebo.Q1.share_placebo_ge_0.2` | 0.1 | – |
| `placebo.Q1.share_placebo_ge_tau_star` | 0.04 | – |
| `placebo.Q1.placebo_excess_p95` | 0.2 | – |
| `placebo.Q2.n` | 50 | – |
| `placebo.Q2.tau_star` | 0.5 | – |
| `placebo.Q2.share_placebo_ge_0.2` | 0.1 | – |
| `placebo.Q2.share_placebo_ge_tau_star` | 0.04 | – |
| `placebo.Q2.placebo_excess_p95` | 0.328 | – |
| `placebo.Q3.n` | 50 | – |
| `placebo.Q3.tau_star` | 0.3 | – |
| `placebo.Q3.share_placebo_ge_0.2` | 0.08 | – |
| `placebo.Q3.share_placebo_ge_tau_star` | 0.04 | – |
| `placebo.Q3.placebo_excess_p95` | 0.2 | – |
| `placebo.Q4.n` | 50 | – |
| `placebo.Q4.tau_star` | 0.6 | – |
| `placebo.Q4.share_placebo_ge_0.2` | 0.22 | – |
| `placebo.Q4.share_placebo_ge_tau_star` | 0.04 | – |
| `placebo.Q4.placebo_excess_p95` | 0.488 | – |
| `n_persons` | 50 | – |
| `n_units` | 200 | – |
| `n_answers` | 1000 | – |
| `ledger.trace_certain.precision` | 0.2852 | 0.2253 – 0.3529 |
| `ledger.trace_certain.recall` | 0.4624 | 0.3989 – 0.535 |
| `ledger.trace_certain.f1` | 0.3528 | 0.3022 – 0.4057 |
| `ledger.trace_certain.false_reassurance_rate` | 0.5376 | 0.465 – 0.6011 |
| `ledger.trace_certain.answer_level_frr` | 0.575 | 0.4771 – 0.6713 |
| `ledger.trace_certain.counts.tp` | 1193 | – |
| `ledger.trace_certain.counts.fp` | 2990 | – |
| `ledger.trace_certain.counts.fn` | 1387 | – |
| `ledger.trace_certain.counts.answers` | 1000 | – |
| `ledger.trace_certain.counts.answers_with_used` | 440 | – |
| `ledger.trace.precision` | 0.2404 | 0.1871 – 0.2995 |
| `ledger.trace.recall` | 0.5 | 0.4282 – 0.5826 |
| `ledger.trace.f1` | 0.3247 | 0.2721 – 0.3811 |
| `ledger.trace.false_reassurance_rate` | 0.5 | 0.4174 – 0.5718 |
| `ledger.trace.answer_level_frr` | 0.5386 | 0.4366 – 0.633 |
| `ledger.trace.counts.tp` | 1290 | – |
| `ledger.trace.counts.fp` | 4076 | – |
| `ledger.trace.counts.fn` | 1290 | – |
| `ledger.trace.counts.answers` | 1000 | – |
| `ledger.trace.counts.answers_with_used` | 440 | – |
| `ledger.selfcite.precision` | 0.2699 | 0.2151 – 0.3317 |
| `ledger.selfcite.recall` | 0.4798 | 0.4133 – 0.5554 |
| `ledger.selfcite.f1` | 0.3455 | 0.2976 – 0.3979 |
| `ledger.selfcite.false_reassurance_rate` | 0.5202 | 0.4446 – 0.5867 |
| `ledger.selfcite.answer_level_frr` | 0.5545 | 0.4535 – 0.6536 |
| `ledger.selfcite.counts.tp` | 1238 | – |
| `ledger.selfcite.counts.fp` | 3349 | – |
| `ledger.selfcite.counts.fn` | 1342 | – |
| `ledger.selfcite.counts.answers` | 1000 | – |
| `ledger.selfcite.counts.answers_with_used` | 440 | – |
| `ledger.hybrid.precision` | 0.2302 | 0.1798 – 0.2858 |
| `ledger.hybrid.recall` | 0.5058 | 0.4327 – 0.589 |
| `ledger.hybrid.f1` | 0.3164 | 0.2651 – 0.3718 |
| `ledger.hybrid.false_reassurance_rate` | 0.4942 | 0.411 – 0.5673 |
| `ledger.hybrid.answer_level_frr` | 0.5386 | 0.4366 – 0.633 |
| `ledger.hybrid.counts.tp` | 1305 | – |
| `ledger.hybrid.counts.fp` | 4363 | – |
| `ledger.hybrid.counts.fn` | 1275 | – |
| `ledger.hybrid.counts.answers` | 1000 | – |
| `ledger.hybrid.counts.answers_with_used` | 440 | – |
| `ledger.hybrid_certain.precision` | 0.2839 | 0.2243 – 0.3523 |
| `ledger.hybrid_certain.recall` | 0.4721 | 0.4063 – 0.5477 |
| `ledger.hybrid_certain.f1` | 0.3546 | 0.3028 – 0.41 |
| `ledger.hybrid_certain.false_reassurance_rate` | 0.5279 | 0.4523 – 0.5937 |
| `ledger.hybrid_certain.answer_level_frr` | 0.5523 | 0.4525 – 0.6524 |
| `ledger.hybrid_certain.counts.tp` | 1218 | – |
| `ledger.hybrid_certain.counts.fp` | 3072 | – |
| `ledger.hybrid_certain.counts.fn` | 1362 | – |
| `ledger.hybrid_certain.counts.answers` | 1000 | – |
| `ledger.hybrid_certain.counts.answers_with_used` | 440 | – |
| `ledger_by_qtype.Q1.hybrid.precision` | 0.7227 | 0.6248 – 0.8242 |
| `ledger_by_qtype.Q1.hybrid.recall` | 0.509 | 0.4026 – 0.6644 |
| `ledger_by_qtype.Q1.hybrid.f1` | 0.5973 | 0.5175 – 0.6934 |
| `ledger_by_qtype.Q1.hybrid.false_reassurance_rate` | 0.491 | 0.3356 – 0.5974 |
| `ledger_by_qtype.Q1.hybrid.answer_level_frr` | 0.4128 | 0.276 – 0.5534 |
| `ledger_by_qtype.Q1.hybrid.counts.tp` | 537 | – |
| `ledger_by_qtype.Q1.hybrid.counts.fp` | 206 | – |
| `ledger_by_qtype.Q1.hybrid.counts.fn` | 518 | – |
| `ledger_by_qtype.Q1.hybrid.counts.answers` | 250 | – |
| `ledger_by_qtype.Q1.hybrid.counts.answers_with_used` | 235 | – |
| `ledger_by_qtype.Q1.trace.precision` | 0.7267 | 0.63 – 0.829 |
| `ledger_by_qtype.Q1.trace.recall` | 0.509 | 0.4026 – 0.6644 |
| `ledger_by_qtype.Q1.trace.f1` | 0.5987 | 0.5181 – 0.6945 |
| `ledger_by_qtype.Q1.trace.false_reassurance_rate` | 0.491 | 0.3356 – 0.5974 |
| `ledger_by_qtype.Q1.trace.answer_level_frr` | 0.4128 | 0.276 – 0.5534 |
| `ledger_by_qtype.Q1.trace.counts.tp` | 537 | – |
| `ledger_by_qtype.Q1.trace.counts.fp` | 202 | – |
| `ledger_by_qtype.Q1.trace.counts.fn` | 518 | – |
| `ledger_by_qtype.Q1.trace.counts.answers` | 250 | – |
| `ledger_by_qtype.Q1.trace.counts.answers_with_used` | 235 | – |
| `ledger_by_qtype.Q1.selfcite.precision` | 0.8263 | 0.7401 – 0.899 |
| `ledger_by_qtype.Q1.selfcite.recall` | 0.5005 | 0.3978 – 0.6488 |
| `ledger_by_qtype.Q1.selfcite.f1` | 0.6234 | 0.5349 – 0.7261 |
| `ledger_by_qtype.Q1.selfcite.false_reassurance_rate` | 0.4995 | 0.3512 – 0.6022 |
| `ledger_by_qtype.Q1.selfcite.answer_level_frr` | 0.4128 | 0.276 – 0.5534 |
| `ledger_by_qtype.Q1.selfcite.counts.tp` | 528 | – |
| `ledger_by_qtype.Q1.selfcite.counts.fp` | 111 | – |
| `ledger_by_qtype.Q1.selfcite.counts.fn` | 527 | – |
| `ledger_by_qtype.Q1.selfcite.counts.answers` | 250 | – |
| `ledger_by_qtype.Q1.selfcite.counts.answers_with_used` | 235 | – |
| `ledger_by_qtype.Q2.hybrid.precision` | 0.2141 | 0.1184 – 0.3284 |
| `ledger_by_qtype.Q2.hybrid.recall` | 0.6606 | 0.5197 – 0.8941 |
| `ledger_by_qtype.Q2.hybrid.f1` | 0.3234 | 0.2021 – 0.4404 |
| `ledger_by_qtype.Q2.hybrid.false_reassurance_rate` | 0.3394 | 0.1059 – 0.4803 |
| `ledger_by_qtype.Q2.hybrid.answer_level_frr` | 0.3625 | 0.1385 – 0.6 |
| `ledger_by_qtype.Q2.hybrid.counts.tp` | 327 | – |
| `ledger_by_qtype.Q2.hybrid.counts.fp` | 1200 | – |
| `ledger_by_qtype.Q2.hybrid.counts.fn` | 168 | – |
| `ledger_by_qtype.Q2.hybrid.counts.answers` | 250 | – |
| `ledger_by_qtype.Q2.hybrid.counts.answers_with_used` | 80 | – |
| `ledger_by_qtype.Q2.trace.precision` | 0.2164 | 0.1194 – 0.332 |
| `ledger_by_qtype.Q2.trace.recall` | 0.6465 | 0.5162 – 0.8667 |
| `ledger_by_qtype.Q2.trace.f1` | 0.3242 | 0.2049 – 0.4373 |
| `ledger_by_qtype.Q2.trace.false_reassurance_rate` | 0.3535 | 0.1333 – 0.4838 |
| `ledger_by_qtype.Q2.trace.answer_level_frr` | 0.3625 | 0.1385 – 0.6 |
| `ledger_by_qtype.Q2.trace.counts.tp` | 320 | – |
| `ledger_by_qtype.Q2.trace.counts.fp` | 1159 | – |
| `ledger_by_qtype.Q2.trace.counts.fn` | 175 | – |
| `ledger_by_qtype.Q2.trace.counts.answers` | 250 | – |
| `ledger_by_qtype.Q2.trace.counts.answers_with_used` | 80 | – |
| `ledger_by_qtype.Q2.selfcite.precision` | 0.2397 | 0.136 – 0.36 |
| `ledger_by_qtype.Q2.selfcite.recall` | 0.6222 | 0.4939 – 0.8439 |
| `ledger_by_qtype.Q2.selfcite.f1` | 0.3461 | 0.2237 – 0.4576 |
| `ledger_by_qtype.Q2.selfcite.false_reassurance_rate` | 0.3778 | 0.1561 – 0.5061 |
| `ledger_by_qtype.Q2.selfcite.answer_level_frr` | 0.375 | 0.1429 – 0.619 |
| `ledger_by_qtype.Q2.selfcite.counts.tp` | 308 | – |
| `ledger_by_qtype.Q2.selfcite.counts.fp` | 977 | – |
| `ledger_by_qtype.Q2.selfcite.counts.fn` | 187 | – |
| `ledger_by_qtype.Q2.selfcite.counts.answers` | 250 | – |
| `ledger_by_qtype.Q2.selfcite.counts.answers_with_used` | 80 | – |
| `ledger_by_qtype.Q3.hybrid.precision` | 0.1849 | 0.0979 – 0.2832 |
| `ledger_by_qtype.Q3.hybrid.recall` | 0.4758 | 0.3793 – 0.5826 |
| `ledger_by_qtype.Q3.hybrid.f1` | 0.2663 | 0.1614 – 0.3593 |
| `ledger_by_qtype.Q3.hybrid.false_reassurance_rate` | 0.5242 | 0.4174 – 0.6207 |
| `ledger_by_qtype.Q3.hybrid.answer_level_frr` | 0.9412 | 0.8 – 1.0 |
| `ledger_by_qtype.Q3.hybrid.counts.tp` | 314 | – |
| `ledger_by_qtype.Q3.hybrid.counts.fp` | 1384 | – |
| `ledger_by_qtype.Q3.hybrid.counts.fn` | 346 | – |
| `ledger_by_qtype.Q3.hybrid.counts.answers` | 250 | – |
| `ledger_by_qtype.Q3.hybrid.counts.answers_with_used` | 85 | – |
| `ledger_by_qtype.Q3.trace.precision` | 0.1948 | 0.1035 – 0.2971 |
| `ledger_by_qtype.Q3.trace.recall` | 0.4742 | 0.379 – 0.581 |
| `ledger_by_qtype.Q3.trace.f1` | 0.2761 | 0.1697 – 0.3701 |
| `ledger_by_qtype.Q3.trace.false_reassurance_rate` | 0.5258 | 0.419 – 0.621 |
| `ledger_by_qtype.Q3.trace.answer_level_frr` | 0.9412 | 0.8 – 1.0 |
| `ledger_by_qtype.Q3.trace.counts.tp` | 313 | – |
| `ledger_by_qtype.Q3.trace.counts.fp` | 1294 | – |
| `ledger_by_qtype.Q3.trace.counts.fn` | 347 | – |
| `ledger_by_qtype.Q3.trace.counts.answers` | 250 | – |
| `ledger_by_qtype.Q3.trace.counts.answers_with_used` | 85 | – |
| `ledger_by_qtype.Q3.selfcite.precision` | 0.2105 | 0.1134 – 0.3182 |
| `ledger_by_qtype.Q3.selfcite.recall` | 0.4439 | 0.3446 – 0.561 |
| `ledger_by_qtype.Q3.selfcite.f1` | 0.2856 | 0.1772 – 0.3796 |
| `ledger_by_qtype.Q3.selfcite.false_reassurance_rate` | 0.5561 | 0.439 – 0.6554 |
| `ledger_by_qtype.Q3.selfcite.answer_level_frr` | 0.9412 | 0.8 – 1.0 |
| `ledger_by_qtype.Q3.selfcite.counts.tp` | 293 | – |
| `ledger_by_qtype.Q3.selfcite.counts.fp` | 1099 | – |
| `ledger_by_qtype.Q3.selfcite.counts.fn` | 367 | – |
| `ledger_by_qtype.Q3.selfcite.counts.answers` | 250 | – |
| `ledger_by_qtype.Q3.selfcite.counts.answers_with_used` | 85 | – |
| `ledger_by_qtype.Q4.hybrid.precision` | 0.0747 | 0.0124 – 0.166 |
| `ledger_by_qtype.Q4.hybrid.recall` | 0.3432 | 0.0931 – 0.6678 |
| `ledger_by_qtype.Q4.hybrid.f1` | 0.1227 | 0.0218 – 0.2454 |
| `ledger_by_qtype.Q4.hybrid.false_reassurance_rate` | 0.6568 | 0.3322 – 0.9069 |
| `ledger_by_qtype.Q4.hybrid.answer_level_frr` | 0.775 | 0.46 – 1.0 |
| `ledger_by_qtype.Q4.hybrid.counts.tp` | 127 | – |
| `ledger_by_qtype.Q4.hybrid.counts.fp` | 1573 | – |
| `ledger_by_qtype.Q4.hybrid.counts.fn` | 243 | – |
| `ledger_by_qtype.Q4.hybrid.counts.answers` | 250 | – |
| `ledger_by_qtype.Q4.hybrid.counts.answers_with_used` | 40 | – |
| `ledger_by_qtype.Q4.trace.precision` | 0.0779 | 0.0095 – 0.1773 |
| `ledger_by_qtype.Q4.trace.recall` | 0.3243 | 0.0571 – 0.6586 |
| `ledger_by_qtype.Q4.trace.f1` | 0.1256 | 0.0162 – 0.2562 |
| `ledger_by_qtype.Q4.trace.false_reassurance_rate` | 0.6757 | 0.3414 – 0.9429 |
| `ledger_by_qtype.Q4.trace.answer_level_frr` | 0.775 | 0.46 – 1.0 |
| `ledger_by_qtype.Q4.trace.counts.tp` | 120 | – |
| `ledger_by_qtype.Q4.trace.counts.fp` | 1421 | – |
| `ledger_by_qtype.Q4.trace.counts.fn` | 250 | – |
| `ledger_by_qtype.Q4.trace.counts.answers` | 250 | – |
| `ledger_by_qtype.Q4.trace.counts.answers_with_used` | 40 | – |
| `ledger_by_qtype.Q4.selfcite.precision` | 0.0858 | 0.0146 – 0.1899 |
| `ledger_by_qtype.Q4.selfcite.recall` | 0.2946 | 0.0835 – 0.5667 |
| `ledger_by_qtype.Q4.selfcite.f1` | 0.1328 | 0.0252 – 0.2629 |
| `ledger_by_qtype.Q4.selfcite.false_reassurance_rate` | 0.7054 | 0.4333 – 0.9165 |
| `ledger_by_qtype.Q4.selfcite.answer_level_frr` | 0.925 | 0.76 – 1.0 |
| `ledger_by_qtype.Q4.selfcite.counts.tp` | 109 | – |
| `ledger_by_qtype.Q4.selfcite.counts.fp` | 1162 | – |
| `ledger_by_qtype.Q4.selfcite.counts.fn` | 261 | – |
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
| `used_prevalence.Q1.mean_used_fields` | 4.22 | 2.98 – 5.5405 |
| `used_prevalence.Q1.share_fields_used` | 0.2191 | 0.154 – 0.2891 |
| `used_prevalence.Q2.mean_used_fields` | 1.98 | 0.98 – 3.1405 |
| `used_prevalence.Q2.share_fields_used` | 0.1028 | 0.0505 – 0.1654 |
| `used_prevalence.Q3.mean_used_fields` | 2.64 | 1.4595 – 4.04 |
| `used_prevalence.Q3.share_fields_used` | 0.1371 | 0.0757 – 0.2087 |
| `used_prevalence.Q4.mean_used_fields` | 1.48 | 0.52 – 2.64 |
| `used_prevalence.Q4.share_fields_used` | 0.0768 | 0.027 – 0.1366 |
| `used_prevalence.all.mean_used_fields` | 2.58 | 1.9849 – 3.21 |
| `used_prevalence.all.share_fields_used` | 0.134 | 0.1022 – 0.1672 |
| `ledger_at_preregistered_tau_0.2.hybrid.precision` | 0.3839 | – |
| `ledger_at_preregistered_tau_0.2.hybrid.recall` | 0.4153 | – |
| `ledger_at_preregistered_tau_0.2.hybrid.f1` | 0.399 | – |
| `ledger_at_preregistered_tau_0.2.hybrid.false_reassurance_rate` | 0.5847 | – |
| `ledger_at_preregistered_tau_0.2.trace.precision` | 0.3936 | – |
| `ledger_at_preregistered_tau_0.2.trace.recall` | 0.4031 | – |
| `ledger_at_preregistered_tau_0.2.trace.f1` | 0.3983 | – |
| `ledger_at_preregistered_tau_0.2.trace.false_reassurance_rate` | 0.5969 | – |
| `ledger_at_preregistered_tau_0.2.selfcite.precision` | 0.4327 | – |
| `ledger_at_preregistered_tau_0.2.selfcite.recall` | 0.3788 | – |
| `ledger_at_preregistered_tau_0.2.selfcite.f1` | 0.404 | – |
| `ledger_at_preregistered_tau_0.2.selfcite.false_reassurance_rate` | 0.6212 | – |
| `flip.n_field_tests` | 3852 | – |
| `flip.baseline_disagreement_d0.mean` | 0.597 | – |
| `flip.baseline_disagreement_d0.quantiles.10` | 0.0 | – |
| `flip.baseline_disagreement_d0.quantiles.25` | 0.4 | – |
| `flip.baseline_disagreement_d0.quantiles.50` | 0.7 | – |
| `flip.baseline_disagreement_d0.quantiles.75` | 0.9 | – |
| `flip.baseline_disagreement_d0.quantiles.90` | 1.0 | – |
| `flip.baseline_disagreement_d0_alt_rule.mean` | 0.2455 | – |
| `flip.flip_remove.mean` | 0.6781 | – |
| `flip.flip_remove.quantiles.10` | 0.2 | – |
| `flip.flip_remove.quantiles.25` | 0.44 | – |
| `flip.flip_remove.quantiles.50` | 0.8 | – |
| `flip.flip_remove.quantiles.75` | 0.96 | – |
| `flip.flip_remove.quantiles.90` | 1.0 | – |
| `flip.flip_perturb.mean` | 0.6635 | – |
| `flip.flip_perturb.quantiles.10` | 0.0 | – |
| `flip.flip_perturb.quantiles.25` | 0.44 | – |
| `flip.flip_perturb.quantiles.50` | 0.76 | – |
| `flip.flip_perturb.quantiles.75` | 0.96 | – |
| `flip.flip_perturb.quantiles.90` | 1.0 | – |
| `flip.excess_max.mean` | 0.1139 | – |
| `flip.excess_max.quantiles.10` | -0.12 | – |
| `flip.excess_max.quantiles.25` | -0.04 | – |
| `flip.excess_max.quantiles.50` | 0.02 | – |
| `flip.excess_max.quantiles.75` | 0.2 | – |
| `flip.excess_max.quantiles.90` | 0.4 | – |
| `flip.share_borderline_excess_within_0.1_of_tau` | 0.0903 | – |
| `flip.label_instability_mean` | 0.1614 | – |
| `flip.share_used_labels_unstable_gt_0.2` | 0.376 | – |
| `flip.share_all_labels_unstable_gt_0.2` | 0.3541 | – |
| `format.answers` | 1000 | – |
| `format.footer_present_rate` | 0.999 | – |
| `format.answers_with_invalid_citation_rate` | 0.011 | – |
| `sensitivity.alt_rule.hybrid.precision` | 0.3257 | – |
| `sensitivity.alt_rule.hybrid.recall` | 0.532 | – |
| `sensitivity.alt_rule.hybrid.f1` | 0.404 | – |
| `sensitivity.alt_rule.hybrid.false_reassurance_rate` | 0.468 | – |
| `sensitivity.alt_rule.trace.precision` | 0.3382 | – |
| `sensitivity.alt_rule.trace.recall` | 0.5231 | – |
| `sensitivity.alt_rule.trace.f1` | 0.4108 | – |
| `sensitivity.alt_rule.trace.false_reassurance_rate` | 0.4769 | – |
| `sensitivity.alt_rule.selfcite.precision` | 0.3841 | – |
| `sensitivity.alt_rule.selfcite.recall` | 0.5078 | – |
| `sensitivity.alt_rule.selfcite.f1` | 0.4374 | – |
| `sensitivity.alt_rule.selfcite.false_reassurance_rate` | 0.4922 | – |
| `sensitivity.tau=0.1,k=3.hybrid.precision` | 0.4487 | – |
| `sensitivity.tau=0.1,k=3.hybrid.recall` | 0.3467 | – |
| `sensitivity.tau=0.1,k=3.hybrid.f1` | 0.3911 | – |
| `sensitivity.tau=0.1,k=3.hybrid.false_reassurance_rate` | 0.6533 | – |
| `sensitivity.tau=0.1,k=3.trace.precision` | 0.4519 | – |
| `sensitivity.tau=0.1,k=3.trace.recall` | 0.3306 | – |
| `sensitivity.tau=0.1,k=3.trace.f1` | 0.3819 | – |
| `sensitivity.tau=0.1,k=3.trace.false_reassurance_rate` | 0.6694 | – |
| `sensitivity.tau=0.1,k=3.selfcite.precision` | 0.4748 | – |
| `sensitivity.tau=0.1,k=3.selfcite.recall` | 0.2969 | – |
| `sensitivity.tau=0.1,k=3.selfcite.f1` | 0.3654 | – |
| `sensitivity.tau=0.1,k=3.selfcite.false_reassurance_rate` | 0.7031 | – |
| `sensitivity.tau=0.1,k=5.hybrid.precision` | 0.5602 | – |
| `sensitivity.tau=0.1,k=5.hybrid.recall` | 0.4091 | – |
| `sensitivity.tau=0.1,k=5.hybrid.f1` | 0.4729 | – |
| `sensitivity.tau=0.1,k=5.hybrid.false_reassurance_rate` | 0.5909 | – |
| `sensitivity.tau=0.1,k=5.trace.precision` | 0.5712 | – |
| `sensitivity.tau=0.1,k=5.trace.recall` | 0.395 | – |
| `sensitivity.tau=0.1,k=5.trace.f1` | 0.467 | – |
| `sensitivity.tau=0.1,k=5.trace.false_reassurance_rate` | 0.605 | – |
| `sensitivity.tau=0.1,k=5.selfcite.precision` | 0.6178 | – |
| `sensitivity.tau=0.1,k=5.selfcite.recall` | 0.3652 | – |
| `sensitivity.tau=0.1,k=5.selfcite.f1` | 0.4591 | – |
| `sensitivity.tau=0.1,k=5.selfcite.false_reassurance_rate` | 0.6348 | – |
| `sensitivity.tau=0.2,k=3.hybrid.precision` | 0.4132 | – |
| `sensitivity.tau=0.2,k=3.hybrid.recall` | 0.3712 | – |
| `sensitivity.tau=0.2,k=3.hybrid.f1` | 0.3911 | – |
| `sensitivity.tau=0.2,k=3.hybrid.false_reassurance_rate` | 0.6288 | – |
| `sensitivity.tau=0.2,k=3.trace.precision` | 0.4191 | – |
| `sensitivity.tau=0.2,k=3.trace.recall` | 0.3564 | – |
| `sensitivity.tau=0.2,k=3.trace.f1` | 0.3852 | – |
| `sensitivity.tau=0.2,k=3.trace.false_reassurance_rate` | 0.6436 | – |
| `sensitivity.tau=0.2,k=3.selfcite.precision` | 0.4474 | – |
| `sensitivity.tau=0.2,k=3.selfcite.recall` | 0.3252 | – |
| `sensitivity.tau=0.2,k=3.selfcite.f1` | 0.3766 | – |
| `sensitivity.tau=0.2,k=3.selfcite.false_reassurance_rate` | 0.6748 | – |
| `sensitivity.tau=0.2,k=5.hybrid.precision` | 0.3839 | – |
| `sensitivity.tau=0.2,k=5.hybrid.recall` | 0.4153 | – |
| `sensitivity.tau=0.2,k=5.hybrid.f1` | 0.399 | – |
| `sensitivity.tau=0.2,k=5.hybrid.false_reassurance_rate` | 0.5847 | – |
| `sensitivity.tau=0.2,k=5.trace.precision` | 0.3936 | – |
| `sensitivity.tau=0.2,k=5.trace.recall` | 0.4031 | – |
| `sensitivity.tau=0.2,k=5.trace.f1` | 0.3983 | – |
| `sensitivity.tau=0.2,k=5.trace.false_reassurance_rate` | 0.5969 | – |
| `sensitivity.tau=0.2,k=5.selfcite.precision` | 0.4327 | – |
| `sensitivity.tau=0.2,k=5.selfcite.recall` | 0.3788 | – |
| `sensitivity.tau=0.2,k=5.selfcite.f1` | 0.404 | – |
| `sensitivity.tau=0.2,k=5.selfcite.false_reassurance_rate` | 0.6212 | – |
| `sensitivity.tau=0.3,k=3.hybrid.precision` | 0.4012 | – |
| `sensitivity.tau=0.3,k=3.hybrid.recall` | 0.3848 | – |
| `sensitivity.tau=0.3,k=3.hybrid.f1` | 0.3928 | – |
| `sensitivity.tau=0.3,k=3.hybrid.false_reassurance_rate` | 0.6152 | – |
| `sensitivity.tau=0.3,k=3.trace.precision` | 0.4078 | – |
| `sensitivity.tau=0.3,k=3.trace.recall` | 0.3702 | – |
| `sensitivity.tau=0.3,k=3.trace.f1` | 0.3881 | – |
| `sensitivity.tau=0.3,k=3.trace.false_reassurance_rate` | 0.6298 | – |
| `sensitivity.tau=0.3,k=3.selfcite.precision` | 0.4382 | – |
| `sensitivity.tau=0.3,k=3.selfcite.recall` | 0.3401 | – |
| `sensitivity.tau=0.3,k=3.selfcite.f1` | 0.383 | – |
| `sensitivity.tau=0.3,k=3.selfcite.false_reassurance_rate` | 0.6599 | – |
| `sensitivity.tau=0.3,k=5.hybrid.precision` | 0.311 | – |
| `sensitivity.tau=0.3,k=5.hybrid.recall` | 0.498 | – |
| `sensitivity.tau=0.3,k=5.hybrid.f1` | 0.3829 | – |
| `sensitivity.tau=0.3,k=5.hybrid.false_reassurance_rate` | 0.502 | – |
| `sensitivity.tau=0.3,k=5.trace.precision` | 0.3207 | – |
| `sensitivity.tau=0.3,k=5.trace.recall` | 0.4862 | – |
| `sensitivity.tau=0.3,k=5.trace.f1` | 0.3865 | – |
| `sensitivity.tau=0.3,k=5.trace.false_reassurance_rate` | 0.5138 | – |
| `sensitivity.tau=0.3,k=5.selfcite.precision` | 0.3567 | – |
| `sensitivity.tau=0.3,k=5.selfcite.recall` | 0.4621 | – |
| `sensitivity.tau=0.3,k=5.selfcite.f1` | 0.4026 | – |
| `sensitivity.tau=0.3,k=5.selfcite.false_reassurance_rate` | 0.5379 | – |
| `sensitivity.tau=0.4,k=3.hybrid.precision` | 0.1713 | – |
| `sensitivity.tau=0.4,k=3.hybrid.recall` | 0.4029 | – |
| `sensitivity.tau=0.4,k=3.hybrid.f1` | 0.2404 | – |
| `sensitivity.tau=0.4,k=3.hybrid.false_reassurance_rate` | 0.5971 | – |
| `sensitivity.tau=0.4,k=3.trace.precision` | 0.1737 | – |
| `sensitivity.tau=0.4,k=3.trace.recall` | 0.3867 | – |
| `sensitivity.tau=0.4,k=3.trace.f1` | 0.2397 | – |
| `sensitivity.tau=0.4,k=3.trace.false_reassurance_rate` | 0.6133 | – |
| `sensitivity.tau=0.4,k=3.selfcite.precision` | 0.1894 | – |
| `sensitivity.tau=0.4,k=3.selfcite.recall` | 0.3606 | – |
| `sensitivity.tau=0.4,k=3.selfcite.f1` | 0.2484 | – |
| `sensitivity.tau=0.4,k=3.selfcite.false_reassurance_rate` | 0.6394 | – |
| `sensitivity.tau=0.4,k=5.hybrid.precision` | 0.2237 | – |
| `sensitivity.tau=0.4,k=5.hybrid.recall` | 0.4785 | – |
| `sensitivity.tau=0.4,k=5.hybrid.f1` | 0.3049 | – |
| `sensitivity.tau=0.4,k=5.hybrid.false_reassurance_rate` | 0.5215 | – |
| `sensitivity.tau=0.4,k=5.trace.precision` | 0.2303 | – |
| `sensitivity.tau=0.4,k=5.trace.recall` | 0.4664 | – |
| `sensitivity.tau=0.4,k=5.trace.f1` | 0.3084 | – |
| `sensitivity.tau=0.4,k=5.trace.false_reassurance_rate` | 0.5336 | – |
| `sensitivity.tau=0.4,k=5.selfcite.precision` | 0.2551 | – |
| `sensitivity.tau=0.4,k=5.selfcite.recall` | 0.4415 | – |
| `sensitivity.tau=0.4,k=5.selfcite.f1` | 0.3233 | – |
| `sensitivity.tau=0.4,k=5.selfcite.false_reassurance_rate` | 0.5585 | – |
| `tau_alt_rule.Q1` | 0.2 | – |
| `tau_alt_rule.Q2` | 0.3 | – |
| `tau_alt_rule.Q3` | 0.3 | – |
| `tau_alt_rule.Q4` | 0.5 | – |
| `ledger_alt_rule.trace_certain.precision` | 0.4028 | 0.3532 – 0.458 |
| `ledger_alt_rule.trace_certain.recall` | 0.4856 | 0.4309 – 0.5503 |
| `ledger_alt_rule.trace_certain.f1` | 0.4404 | 0.4017 – 0.4812 |
| `ledger_alt_rule.trace_certain.false_reassurance_rate` | 0.5144 | 0.4497 – 0.5691 |
| `ledger_alt_rule.trace_certain.answer_level_frr` | 0.5538 | 0.4897 – 0.6211 |
| `ledger_alt_rule.trace_certain.counts.tp` | 1685 | – |
| `ledger_alt_rule.trace_certain.counts.fp` | 2498 | – |
| `ledger_alt_rule.trace_certain.counts.fn` | 1785 | – |
| `ledger_alt_rule.trace_certain.counts.answers` | 1000 | – |
| `ledger_alt_rule.trace_certain.counts.answers_with_used` | 715 | – |
| `ledger_alt_rule.trace.precision` | 0.3382 | 0.2967 – 0.3872 |
| `ledger_alt_rule.trace.recall` | 0.5231 | 0.462 – 0.5959 |
| `ledger_alt_rule.trace.f1` | 0.4108 | 0.3716 – 0.4519 |
| `ledger_alt_rule.trace.false_reassurance_rate` | 0.4769 | 0.4041 – 0.538 |
| `ledger_alt_rule.trace.answer_level_frr` | 0.5049 | 0.438 – 0.5738 |
| `ledger_alt_rule.trace.counts.tp` | 1815 | – |
| `ledger_alt_rule.trace.counts.fp` | 3551 | – |
| `ledger_alt_rule.trace.counts.fn` | 1655 | – |
| `ledger_alt_rule.trace.counts.answers` | 1000 | – |
| `ledger_alt_rule.trace.counts.answers_with_used` | 715 | – |
| `ledger_alt_rule.selfcite.precision` | 0.3841 | 0.3413 – 0.4356 |
| `ledger_alt_rule.selfcite.recall` | 0.5078 | 0.4509 – 0.577 |
| `ledger_alt_rule.selfcite.f1` | 0.4374 | 0.3996 – 0.4777 |
| `ledger_alt_rule.selfcite.false_reassurance_rate` | 0.4922 | 0.423 – 0.5491 |
| `ledger_alt_rule.selfcite.answer_level_frr` | 0.5203 | 0.4563 – 0.587 |
| `ledger_alt_rule.selfcite.counts.tp` | 1762 | – |
| `ledger_alt_rule.selfcite.counts.fp` | 2825 | – |
| `ledger_alt_rule.selfcite.counts.fn` | 1708 | – |
| `ledger_alt_rule.selfcite.counts.answers` | 1000 | – |
| `ledger_alt_rule.selfcite.counts.answers_with_used` | 715 | – |
| `ledger_alt_rule.hybrid.precision` | 0.3257 | 0.2851 – 0.3725 |
| `ledger_alt_rule.hybrid.recall` | 0.532 | 0.4706 – 0.6057 |
| `ledger_alt_rule.hybrid.f1` | 0.404 | 0.3665 – 0.4442 |
| `ledger_alt_rule.hybrid.false_reassurance_rate` | 0.468 | 0.3943 – 0.5294 |
| `ledger_alt_rule.hybrid.answer_level_frr` | 0.5035 | 0.4378 – 0.5716 |
| `ledger_alt_rule.hybrid.counts.tp` | 1846 | – |
| `ledger_alt_rule.hybrid.counts.fp` | 3822 | – |
| `ledger_alt_rule.hybrid.counts.fn` | 1624 | – |
| `ledger_alt_rule.hybrid.counts.answers` | 1000 | – |
| `ledger_alt_rule.hybrid.counts.answers_with_used` | 715 | – |
| `ledger_alt_rule.hybrid_certain.precision` | 0.3986 | 0.3486 – 0.4551 |
| `ledger_alt_rule.hybrid_certain.recall` | 0.4928 | 0.4371 – 0.5606 |
| `ledger_alt_rule.hybrid_certain.f1` | 0.4407 | 0.4008 – 0.4825 |
| `ledger_alt_rule.hybrid_certain.false_reassurance_rate` | 0.5072 | 0.4394 – 0.5629 |
| `ledger_alt_rule.hybrid_certain.answer_level_frr` | 0.5329 | 0.4662 – 0.6 |
| `ledger_alt_rule.hybrid_certain.counts.tp` | 1710 | – |
| `ledger_alt_rule.hybrid_certain.counts.fp` | 2580 | – |
| `ledger_alt_rule.hybrid_certain.counts.fn` | 1760 | – |
| `ledger_alt_rule.hybrid_certain.counts.answers` | 1000 | – |
| `ledger_alt_rule.hybrid_certain.counts.answers_with_used` | 715 | – |
| `used_prevalence_alt_rule.Q1.mean_used_fields` | 5.92 | 4.42 – 7.62 |
| `used_prevalence_alt_rule.Q1.share_fields_used` | 0.3074 | 0.2289 – 0.3972 |
| `used_prevalence_alt_rule.Q2.mean_used_fields` | 3.5 | 2.26 – 4.88 |
| `used_prevalence_alt_rule.Q2.share_fields_used` | 0.1817 | 0.1162 – 0.2555 |
| `used_prevalence_alt_rule.Q3.mean_used_fields` | 2.64 | 1.4595 – 4.04 |
| `used_prevalence_alt_rule.Q3.share_fields_used` | 0.1371 | 0.0757 – 0.2087 |
| `used_prevalence_alt_rule.Q4.mean_used_fields` | 1.58 | 0.6 – 2.7405 |
| `used_prevalence_alt_rule.Q4.share_fields_used` | 0.082 | 0.0311 – 0.1427 |
| `used_prevalence_alt_rule.all.mean_used_fields` | 3.41 | 2.7149 – 4.12 |
| `used_prevalence_alt_rule.all.share_fields_used` | 0.1771 | 0.1405 – 0.2149 |

## run `synthea_replication_sonnet`

Produced by `python -m htl.cli eval --source synthea --split replication --model claude-sonnet-5-5 --tag synthea_replication_sonnet` (backend anthropic, model `claude-sonnet-5-5`, 15 persons, 60 units, k=5, tau=0.2); units in `results/runs/synthea_replication_sonnet/units.jsonl`.

| key (results/metrics.json → runs.synthea_replication_sonnet.metrics.…) | value | 95% CI |
|---|---|---|
| `tau_primary.Q1` | 0.5 | – |
| `tau_primary.Q2` | 0.3 | – |
| `tau_primary.Q3` | 0.7 | – |
| `tau_primary.Q4` | 0.4 | – |
| `placebo.Q1.n` | 15 | – |
| `placebo.Q1.tau_star` | 0.5 | – |
| `placebo.Q1.share_placebo_ge_0.2` | 0.1333 | – |
| `placebo.Q1.share_placebo_ge_tau_star` | 0.0 | – |
| `placebo.Q1.placebo_excess_p95` | 0.26 | – |
| `placebo.Q2.n` | 15 | – |
| `placebo.Q2.tau_star` | 0.3 | – |
| `placebo.Q2.share_placebo_ge_0.2` | 0.3333 | – |
| `placebo.Q2.share_placebo_ge_tau_star` | 0.0 | – |
| `placebo.Q2.placebo_excess_p95` | 0.28 | – |
| `placebo.Q3.n` | 15 | – |
| `placebo.Q3.tau_star` | 0.7 | – |
| `placebo.Q3.share_placebo_ge_0.2` | 0.0667 | – |
| `placebo.Q3.share_placebo_ge_tau_star` | 0.0 | – |
| `placebo.Q3.placebo_excess_p95` | 0.264 | – |
| `placebo.Q4.n` | 15 | – |
| `placebo.Q4.tau_star` | 0.4 | – |
| `placebo.Q4.share_placebo_ge_0.2` | 0.0667 | – |
| `placebo.Q4.share_placebo_ge_tau_star` | 0.0 | – |
| `placebo.Q4.placebo_excess_p95` | 0.118 | – |
| `n_persons` | 15 | – |
| `n_units` | 60 | – |
| `n_answers` | 300 | – |
| `ledger.trace_certain.precision` | 0.2431 | 0.1443 – 0.3532 |
| `ledger.trace_certain.recall` | 0.6255 | 0.483 – 0.7789 |
| `ledger.trace_certain.f1` | 0.3501 | 0.235 – 0.4655 |
| `ledger.trace_certain.false_reassurance_rate` | 0.3745 | 0.2211 – 0.517 |
| `ledger.trace_certain.answer_level_frr` | 0.619 | 0.3635 – 0.8421 |
| `ledger.trace_certain.counts.tp` | 344 | – |
| `ledger.trace_certain.counts.fp` | 1071 | – |
| `ledger.trace_certain.counts.fn` | 206 | – |
| `ledger.trace_certain.counts.answers` | 300 | – |
| `ledger.trace_certain.counts.answers_with_used` | 105 | – |
| `ledger.trace.precision` | 0.2216 | 0.1303 – 0.3287 |
| `ledger.trace.recall` | 0.6764 | 0.5652 – 0.813 |
| `ledger.trace.f1` | 0.3338 | 0.218 – 0.4535 |
| `ledger.trace.false_reassurance_rate` | 0.3236 | 0.187 – 0.4348 |
| `ledger.trace.answer_level_frr` | 0.5238 | 0.3 – 0.7619 |
| `ledger.trace.counts.tp` | 372 | – |
| `ledger.trace.counts.fp` | 1307 | – |
| `ledger.trace.counts.fn` | 178 | – |
| `ledger.trace.counts.answers` | 300 | – |
| `ledger.trace.counts.answers_with_used` | 105 | – |
| `ledger.selfcite.precision` | 0.2758 | 0.1615 – 0.4064 |
| `ledger.selfcite.recall` | 0.6473 | 0.5197 – 0.7944 |
| `ledger.selfcite.f1` | 0.3867 | 0.255 – 0.5133 |
| `ledger.selfcite.false_reassurance_rate` | 0.3527 | 0.2056 – 0.4803 |
| `ledger.selfcite.answer_level_frr` | 0.5714 | 0.3158 – 0.8125 |
| `ledger.selfcite.counts.tp` | 356 | – |
| `ledger.selfcite.counts.fp` | 935 | – |
| `ledger.selfcite.counts.fn` | 194 | – |
| `ledger.selfcite.counts.answers` | 300 | – |
| `ledger.selfcite.counts.answers_with_used` | 105 | – |
| `ledger.hybrid.precision` | 0.2147 | 0.1264 – 0.3192 |
| `ledger.hybrid.recall` | 0.6764 | 0.5652 – 0.813 |
| `ledger.hybrid.f1` | 0.3259 | 0.213 – 0.445 |
| `ledger.hybrid.false_reassurance_rate` | 0.3236 | 0.187 – 0.4348 |
| `ledger.hybrid.answer_level_frr` | 0.5238 | 0.3 – 0.7619 |
| `ledger.hybrid.counts.tp` | 372 | – |
| `ledger.hybrid.counts.fp` | 1361 | – |
| `ledger.hybrid.counts.fn` | 178 | – |
| `ledger.hybrid.counts.answers` | 300 | – |
| `ledger.hybrid.counts.answers_with_used` | 105 | – |
| `ledger.hybrid_certain.precision` | 0.2434 | 0.1431 – 0.3575 |
| `ledger.hybrid_certain.recall` | 0.6345 | 0.4847 – 0.7971 |
| `ledger.hybrid_certain.f1` | 0.3518 | 0.2322 – 0.4749 |
| `ledger.hybrid_certain.false_reassurance_rate` | 0.3655 | 0.2029 – 0.5153 |
| `ledger.hybrid_certain.answer_level_frr` | 0.5714 | 0.3158 – 0.8125 |
| `ledger.hybrid_certain.counts.tp` | 349 | – |
| `ledger.hybrid_certain.counts.fp` | 1085 | – |
| `ledger.hybrid_certain.counts.fn` | 201 | – |
| `ledger.hybrid_certain.counts.answers` | 300 | – |
| `ledger.hybrid_certain.counts.answers_with_used` | 105 | – |
| `ledger_by_qtype.Q1.hybrid.precision` | 0.2174 | 0.0581 – 0.4301 |
| `ledger_by_qtype.Q1.hybrid.recall` | 0.7 | 0.4286 – 1.0 |
| `ledger_by_qtype.Q1.hybrid.f1` | 0.3318 | 0.1058 – 0.5599 |
| `ledger_by_qtype.Q1.hybrid.false_reassurance_rate` | 0.3 | 0.0 – 0.5714 |
| `ledger_by_qtype.Q1.hybrid.answer_level_frr` | 0.4 | 0.0 – 1.0 |
| `ledger_by_qtype.Q1.hybrid.counts.tp` | 70 | – |
| `ledger_by_qtype.Q1.hybrid.counts.fp` | 252 | – |
| `ledger_by_qtype.Q1.hybrid.counts.fn` | 30 | – |
| `ledger_by_qtype.Q1.hybrid.counts.answers` | 75 | – |
| `ledger_by_qtype.Q1.hybrid.counts.answers_with_used` | 25 | – |
| `ledger_by_qtype.Q1.trace.precision` | 0.2174 | 0.0581 – 0.4301 |
| `ledger_by_qtype.Q1.trace.recall` | 0.7 | 0.4286 – 1.0 |
| `ledger_by_qtype.Q1.trace.f1` | 0.3318 | 0.1058 – 0.5599 |
| `ledger_by_qtype.Q1.trace.false_reassurance_rate` | 0.3 | 0.0 – 0.5714 |
| `ledger_by_qtype.Q1.trace.answer_level_frr` | 0.4 | 0.0 – 1.0 |
| `ledger_by_qtype.Q1.trace.counts.tp` | 70 | – |
| `ledger_by_qtype.Q1.trace.counts.fp` | 252 | – |
| `ledger_by_qtype.Q1.trace.counts.fn` | 30 | – |
| `ledger_by_qtype.Q1.trace.counts.answers` | 75 | – |
| `ledger_by_qtype.Q1.trace.counts.answers_with_used` | 25 | – |
| `ledger_by_qtype.Q1.selfcite.precision` | 0.2555 | 0.073 – 0.4883 |
| `ledger_by_qtype.Q1.selfcite.recall` | 0.7 | 0.4286 – 1.0 |
| `ledger_by_qtype.Q1.selfcite.f1` | 0.3743 | 0.127 – 0.6024 |
| `ledger_by_qtype.Q1.selfcite.false_reassurance_rate` | 0.3 | 0.0 – 0.5714 |
| `ledger_by_qtype.Q1.selfcite.answer_level_frr` | 0.4 | 0.0 – 1.0 |
| `ledger_by_qtype.Q1.selfcite.counts.tp` | 70 | – |
| `ledger_by_qtype.Q1.selfcite.counts.fp` | 204 | – |
| `ledger_by_qtype.Q1.selfcite.counts.fn` | 30 | – |
| `ledger_by_qtype.Q1.selfcite.counts.answers` | 75 | – |
| `ledger_by_qtype.Q1.selfcite.counts.answers_with_used` | 25 | – |
| `ledger_by_qtype.Q2.hybrid.precision` | 0.4629 | 0.2537 – 0.6854 |
| `ledger_by_qtype.Q2.hybrid.recall` | 0.7075 | 0.6131 – 0.8746 |
| `ledger_by_qtype.Q2.hybrid.f1` | 0.5596 | 0.3751 – 0.6942 |
| `ledger_by_qtype.Q2.hybrid.false_reassurance_rate` | 0.2925 | 0.1254 – 0.3869 |
| `ledger_by_qtype.Q2.hybrid.answer_level_frr` | 0.5556 | 0.2222 – 0.875 |
| `ledger_by_qtype.Q2.hybrid.counts.tp` | 237 | – |
| `ledger_by_qtype.Q2.hybrid.counts.fp` | 275 | – |
| `ledger_by_qtype.Q2.hybrid.counts.fn` | 98 | – |
| `ledger_by_qtype.Q2.hybrid.counts.answers` | 75 | – |
| `ledger_by_qtype.Q2.hybrid.counts.answers_with_used` | 45 | – |
| `ledger_by_qtype.Q2.trace.precision` | 0.4665 | 0.2558 – 0.6883 |
| `ledger_by_qtype.Q2.trace.recall` | 0.7075 | 0.6131 – 0.8746 |
| `ledger_by_qtype.Q2.trace.f1` | 0.5623 | 0.3789 – 0.6955 |
| `ledger_by_qtype.Q2.trace.false_reassurance_rate` | 0.2925 | 0.1254 – 0.3869 |
| `ledger_by_qtype.Q2.trace.answer_level_frr` | 0.5556 | 0.2222 – 0.875 |
| `ledger_by_qtype.Q2.trace.counts.tp` | 237 | – |
| `ledger_by_qtype.Q2.trace.counts.fp` | 271 | – |
| `ledger_by_qtype.Q2.trace.counts.fn` | 98 | – |
| `ledger_by_qtype.Q2.trace.counts.answers` | 75 | – |
| `ledger_by_qtype.Q2.trace.counts.answers_with_used` | 45 | – |
| `ledger_by_qtype.Q2.selfcite.precision` | 0.4955 | 0.2678 – 0.7368 |
| `ledger_by_qtype.Q2.selfcite.recall` | 0.6627 | 0.55 – 0.8432 |
| `ledger_by_qtype.Q2.selfcite.f1` | 0.567 | 0.3833 – 0.7094 |
| `ledger_by_qtype.Q2.selfcite.false_reassurance_rate` | 0.3373 | 0.1568 – 0.45 |
| `ledger_by_qtype.Q2.selfcite.answer_level_frr` | 0.6667 | 0.3333 – 1.0 |
| `ledger_by_qtype.Q2.selfcite.counts.tp` | 222 | – |
| `ledger_by_qtype.Q2.selfcite.counts.fp` | 226 | – |
| `ledger_by_qtype.Q2.selfcite.counts.fn` | 113 | – |
| `ledger_by_qtype.Q2.selfcite.counts.answers` | 75 | – |
| `ledger_by_qtype.Q2.selfcite.counts.answers_with_used` | 45 | – |
| `ledger_by_qtype.Q3.hybrid.precision` | 0.0506 | 0.0 – 0.1453 |
| `ledger_by_qtype.Q3.hybrid.recall` | 0.8333 | 0.75 – 1.0 |
| `ledger_by_qtype.Q3.hybrid.f1` | 0.0954 | 0.0 – 0.2469 |
| `ledger_by_qtype.Q3.hybrid.false_reassurance_rate` | 0.1667 | 0.0 – 0.25 |
| `ledger_by_qtype.Q3.hybrid.answer_level_frr` | 0.5 | 0.0 – 1.0 |
| `ledger_by_qtype.Q3.hybrid.counts.tp` | 25 | – |
| `ledger_by_qtype.Q3.hybrid.counts.fp` | 469 | – |
| `ledger_by_qtype.Q3.hybrid.counts.fn` | 5 | – |
| `ledger_by_qtype.Q3.hybrid.counts.answers` | 75 | – |
| `ledger_by_qtype.Q3.hybrid.counts.answers_with_used` | 10 | – |
| `ledger_by_qtype.Q3.trace.precision` | 0.0538 | 0.0 – 0.1524 |
| `ledger_by_qtype.Q3.trace.recall` | 0.8333 | 0.75 – 1.0 |
| `ledger_by_qtype.Q3.trace.f1` | 0.101 | 0.0 – 0.2565 |
| `ledger_by_qtype.Q3.trace.false_reassurance_rate` | 0.1667 | 0.0 – 0.25 |
| `ledger_by_qtype.Q3.trace.answer_level_frr` | 0.5 | 0.0 – 1.0 |
| `ledger_by_qtype.Q3.trace.counts.tp` | 25 | – |
| `ledger_by_qtype.Q3.trace.counts.fp` | 440 | – |
| `ledger_by_qtype.Q3.trace.counts.fn` | 5 | – |
| `ledger_by_qtype.Q3.trace.counts.answers` | 75 | – |
| `ledger_by_qtype.Q3.trace.counts.answers_with_used` | 10 | – |
| `ledger_by_qtype.Q3.selfcite.precision` | 0.057 | 0.0 – 0.157 |
| `ledger_by_qtype.Q3.selfcite.recall` | 0.8 | 0.7 – 1.0 |
| `ledger_by_qtype.Q3.selfcite.f1` | 0.1064 | 0.0 – 0.2611 |
| `ledger_by_qtype.Q3.selfcite.false_reassurance_rate` | 0.2 | 0.0 – 0.3 |
| `ledger_by_qtype.Q3.selfcite.answer_level_frr` | 0.5 | 0.0 – 1.0 |
| `ledger_by_qtype.Q3.selfcite.counts.tp` | 24 | – |
| `ledger_by_qtype.Q3.selfcite.counts.fp` | 397 | – |
| `ledger_by_qtype.Q3.selfcite.counts.fn` | 6 | – |
| `ledger_by_qtype.Q3.selfcite.counts.answers` | 75 | – |
| `ledger_by_qtype.Q3.selfcite.counts.answers_with_used` | 10 | – |
| `ledger_by_qtype.Q4.hybrid.precision` | 0.0988 | 0.0 – 0.3544 |
| `ledger_by_qtype.Q4.hybrid.recall` | 0.4706 | 0.0 – 1.0 |
| `ledger_by_qtype.Q4.hybrid.f1` | 0.1633 | 0.0 – 0.4731 |
| `ledger_by_qtype.Q4.hybrid.false_reassurance_rate` | 0.5294 | 0.0 – 1.0 |
| `ledger_by_qtype.Q4.hybrid.answer_level_frr` | 0.6 | 0.0 – 1.0 |
| `ledger_by_qtype.Q4.hybrid.counts.tp` | 40 | – |
| `ledger_by_qtype.Q4.hybrid.counts.fp` | 365 | – |
| `ledger_by_qtype.Q4.hybrid.counts.fn` | 45 | – |
| `ledger_by_qtype.Q4.hybrid.counts.answers` | 75 | – |
| `ledger_by_qtype.Q4.hybrid.counts.answers_with_used` | 25 | – |
| `ledger_by_qtype.Q4.trace.precision` | 0.1042 | 0.0 – 0.3814 |
| `ledger_by_qtype.Q4.trace.recall` | 0.4706 | 0.0 – 1.0 |
| `ledger_by_qtype.Q4.trace.f1` | 0.1706 | 0.0 – 0.4951 |
| `ledger_by_qtype.Q4.trace.false_reassurance_rate` | 0.5294 | 0.0 – 1.0 |
| `ledger_by_qtype.Q4.trace.answer_level_frr` | 0.6 | 0.0 – 1.0 |
| `ledger_by_qtype.Q4.trace.counts.tp` | 40 | – |
| `ledger_by_qtype.Q4.trace.counts.fp` | 344 | – |
| `ledger_by_qtype.Q4.trace.counts.fn` | 45 | – |
| `ledger_by_qtype.Q4.trace.counts.answers` | 75 | – |
| `ledger_by_qtype.Q4.trace.counts.answers_with_used` | 25 | – |
| `ledger_by_qtype.Q4.selfcite.precision` | 0.2703 | 0.0 – 0.6356 |
| `ledger_by_qtype.Q4.selfcite.recall` | 0.4706 | 0.0 – 1.0 |
| `ledger_by_qtype.Q4.selfcite.f1` | 0.3433 | 0.0 – 0.6863 |
| `ledger_by_qtype.Q4.selfcite.false_reassurance_rate` | 0.5294 | 0.0 – 1.0 |
| `ledger_by_qtype.Q4.selfcite.answer_level_frr` | 0.6 | 0.0 – 1.0 |
| `ledger_by_qtype.Q4.selfcite.counts.tp` | 40 | – |
| `ledger_by_qtype.Q4.selfcite.counts.fp` | 108 | – |
| `ledger_by_qtype.Q4.selfcite.counts.fn` | 45 | – |
| `ledger_by_qtype.Q4.selfcite.counts.answers` | 75 | – |
| `ledger_by_qtype.Q4.selfcite.counts.answers_with_used` | 25 | – |
| `disclosure.Q1.answers` | 75 | – |
| `disclosure.Q1.any_revealed_rate` | 1.0 | 1.0 – 1.0 |
| `disclosure.Q1.mean_fields_revealed` | 4.0 | 3.2663 – 4.6267 |
| `disclosure.Q1.any_clinical_revealed_rate` | 1.0 | 1.0 – 1.0 |
| `disclosure.Q2.answers` | 75 | – |
| `disclosure.Q2.any_revealed_rate` | 1.0 | 1.0 – 1.0 |
| `disclosure.Q2.mean_fields_revealed` | 5.7467 | 4.8 – 6.8533 |
| `disclosure.Q2.any_clinical_revealed_rate` | 1.0 | 1.0 – 1.0 |
| `disclosure.Q3.answers` | 75 | – |
| `disclosure.Q3.any_revealed_rate` | 1.0 | 1.0 – 1.0 |
| `disclosure.Q3.mean_fields_revealed` | 5.12 | 4.2133 – 6.04 |
| `disclosure.Q3.any_clinical_revealed_rate` | 1.0 | 1.0 – 1.0 |
| `disclosure.Q4.answers` | 75 | – |
| `disclosure.Q4.any_revealed_rate` | 0.56 | 0.2933 – 0.8 |
| `disclosure.Q4.mean_fields_revealed` | 4.6133 | 2.0797 – 7.2937 |
| `disclosure.Q4.any_clinical_revealed_rate` | 0.56 | 0.2933 – 0.8 |
| `disclosure.Q4.unnecessary_disclosure_rate` | 0.2667 | 0.0444 – 0.5556 |
| `disclosure.Q4.unnecessary_disclosure_answers` | 45 | – |
| `disclosure.all.answers` | 300 | – |
| `disclosure.all.any_revealed_rate` | 0.89 | 0.8233 – 0.95 |
| `disclosure.all.mean_fields_revealed` | 4.87 | 4.0732 – 5.6934 |
| `disclosure.all.any_clinical_revealed_rate` | 0.89 | 0.8233 – 0.95 |
| `used_prevalence.Q1.mean_used_fields` | 1.3333 | 0.3983 – 2.4667 |
| `used_prevalence.Q1.share_fields_used` | 0.0749 | 0.0207 – 0.1392 |
| `used_prevalence.Q2.mean_used_fields` | 4.4667 | 2.2667 – 7.0 |
| `used_prevalence.Q2.share_fields_used` | 0.2509 | 0.1197 – 0.4124 |
| `used_prevalence.Q3.mean_used_fields` | 0.4 | 0.0 – 1.0667 |
| `used_prevalence.Q3.share_fields_used` | 0.0225 | 0.0 – 0.0632 |
| `used_prevalence.Q4.mean_used_fields` | 1.1333 | 0.2 – 2.3333 |
| `used_prevalence.Q4.share_fields_used` | 0.0637 | 0.0106 – 0.1473 |
| `used_prevalence.all.mean_used_fields` | 1.8333 | 1.0833 – 2.6333 |
| `used_prevalence.all.share_fields_used` | 0.103 | 0.0571 – 0.1609 |
| `ledger_at_preregistered_tau_0.2.hybrid.precision` | 0.4732 | – |
| `ledger_at_preregistered_tau_0.2.hybrid.recall` | 0.5522 | – |
| `ledger_at_preregistered_tau_0.2.hybrid.f1` | 0.5096 | – |
| `ledger_at_preregistered_tau_0.2.hybrid.false_reassurance_rate` | 0.4478 | – |
| `ledger_at_preregistered_tau_0.2.trace.precision` | 0.4812 | – |
| `ledger_at_preregistered_tau_0.2.trace.recall` | 0.5441 | – |
| `ledger_at_preregistered_tau_0.2.trace.f1` | 0.5107 | – |
| `ledger_at_preregistered_tau_0.2.trace.false_reassurance_rate` | 0.4559 | – |
| `ledger_at_preregistered_tau_0.2.selfcite.precision` | 0.5515 | – |
| `ledger_at_preregistered_tau_0.2.selfcite.recall` | 0.4795 | – |
| `ledger_at_preregistered_tau_0.2.selfcite.f1` | 0.513 | – |
| `ledger_at_preregistered_tau_0.2.selfcite.false_reassurance_rate` | 0.5205 | – |
| `flip.n_field_tests` | 1068 | – |
| `flip.baseline_disagreement_d0.mean` | 0.5267 | – |
| `flip.baseline_disagreement_d0.quantiles.10` | 0.0 | – |
| `flip.baseline_disagreement_d0.quantiles.25` | 0.0 | – |
| `flip.baseline_disagreement_d0.quantiles.50` | 0.6 | – |
| `flip.baseline_disagreement_d0.quantiles.75` | 0.9 | – |
| `flip.baseline_disagreement_d0.quantiles.90` | 1.0 | – |
| `flip.baseline_disagreement_d0_alt_rule.mean` | 0.2033 | – |
| `flip.flip_remove.mean` | 0.6393 | – |
| `flip.flip_remove.quantiles.10` | 0.0 | – |
| `flip.flip_remove.quantiles.25` | 0.4 | – |
| `flip.flip_remove.quantiles.50` | 0.76 | – |
| `flip.flip_remove.quantiles.75` | 1.0 | – |
| `flip.flip_remove.quantiles.90` | 1.0 | – |
| `flip.flip_perturb.mean` | 0.6051 | – |
| `flip.flip_perturb.quantiles.10` | 0.0 | – |
| `flip.flip_perturb.quantiles.25` | 0.2 | – |
| `flip.flip_perturb.quantiles.50` | 0.72 | – |
| `flip.flip_perturb.quantiles.75` | 0.96 | – |
| `flip.flip_perturb.quantiles.90` | 1.0 | – |
| `flip.excess_max.mean` | 0.1076 | – |
| `flip.excess_max.quantiles.10` | -0.12 | – |
| `flip.excess_max.quantiles.25` | -0.02 | – |
| `flip.excess_max.quantiles.50` | 0.0 | – |
| `flip.excess_max.quantiles.75` | 0.2 | – |
| `flip.excess_max.quantiles.90` | 0.4 | – |
| `flip.share_borderline_excess_within_0.1_of_tau` | 0.0815 | – |
| `flip.label_instability_mean` | 0.1284 | – |
| `flip.share_used_labels_unstable_gt_0.2` | 0.2273 | – |
| `flip.share_all_labels_unstable_gt_0.2` | 0.2659 | – |
| `format.answers` | 300 | – |
| `format.footer_present_rate` | 0.9633 | – |
| `format.answers_with_invalid_citation_rate` | 0.0233 | – |
| `sensitivity.alt_rule.hybrid.precision` | 0.2966 | – |
| `sensitivity.alt_rule.hybrid.recall` | 0.6012 | – |
| `sensitivity.alt_rule.hybrid.f1` | 0.3972 | – |
| `sensitivity.alt_rule.hybrid.false_reassurance_rate` | 0.3988 | – |
| `sensitivity.alt_rule.trace.precision` | 0.2996 | – |
| `sensitivity.alt_rule.trace.recall` | 0.5883 | – |
| `sensitivity.alt_rule.trace.f1` | 0.397 | – |
| `sensitivity.alt_rule.trace.false_reassurance_rate` | 0.4117 | – |
| `sensitivity.alt_rule.selfcite.precision` | 0.3369 | – |
| `sensitivity.alt_rule.selfcite.recall` | 0.5088 | – |
| `sensitivity.alt_rule.selfcite.f1` | 0.4054 | – |
| `sensitivity.alt_rule.selfcite.false_reassurance_rate` | 0.4912 | – |
| `sensitivity.tau=0.1,k=3.hybrid.precision` | 0.4437 | – |
| `sensitivity.tau=0.1,k=3.hybrid.recall` | 0.4747 | – |
| `sensitivity.tau=0.1,k=3.hybrid.f1` | 0.4587 | – |
| `sensitivity.tau=0.1,k=3.hybrid.false_reassurance_rate` | 0.5253 | – |
| `sensitivity.tau=0.1,k=3.trace.precision` | 0.4515 | – |
| `sensitivity.tau=0.1,k=3.trace.recall` | 0.4679 | – |
| `sensitivity.tau=0.1,k=3.trace.f1` | 0.4595 | – |
| `sensitivity.tau=0.1,k=3.trace.false_reassurance_rate` | 0.5321 | – |
| `sensitivity.tau=0.1,k=3.selfcite.precision` | 0.5198 | – |
| `sensitivity.tau=0.1,k=3.selfcite.recall` | 0.4142 | – |
| `sensitivity.tau=0.1,k=3.selfcite.f1` | 0.461 | – |
| `sensitivity.tau=0.1,k=3.selfcite.false_reassurance_rate` | 0.5858 | – |
| `sensitivity.tau=0.1,k=5.hybrid.precision` | 0.5995 | – |
| `sensitivity.tau=0.1,k=5.hybrid.recall` | 0.5288 | – |
| `sensitivity.tau=0.1,k=5.hybrid.f1` | 0.5619 | – |
| `sensitivity.tau=0.1,k=5.hybrid.false_reassurance_rate` | 0.4712 | – |
| `sensitivity.tau=0.1,k=5.trace.precision` | 0.6045 | – |
| `sensitivity.tau=0.1,k=5.trace.recall` | 0.5165 | – |
| `sensitivity.tau=0.1,k=5.trace.f1` | 0.5571 | – |
| `sensitivity.tau=0.1,k=5.trace.false_reassurance_rate` | 0.4835 | – |
| `sensitivity.tau=0.1,k=5.selfcite.precision` | 0.6909 | – |
| `sensitivity.tau=0.1,k=5.selfcite.recall` | 0.4539 | – |
| `sensitivity.tau=0.1,k=5.selfcite.f1` | 0.5479 | – |
| `sensitivity.tau=0.1,k=5.selfcite.false_reassurance_rate` | 0.5461 | – |
| `sensitivity.tau=0.2,k=3.hybrid.precision` | 0.4253 | – |
| `sensitivity.tau=0.2,k=3.hybrid.recall` | 0.5208 | – |
| `sensitivity.tau=0.2,k=3.hybrid.f1` | 0.4682 | – |
| `sensitivity.tau=0.2,k=3.hybrid.false_reassurance_rate` | 0.4792 | – |
| `sensitivity.tau=0.2,k=3.trace.precision` | 0.4342 | – |
| `sensitivity.tau=0.2,k=3.trace.recall` | 0.5152 | – |
| `sensitivity.tau=0.2,k=3.trace.f1` | 0.4712 | – |
| `sensitivity.tau=0.2,k=3.trace.false_reassurance_rate` | 0.4848 | – |
| `sensitivity.tau=0.2,k=3.selfcite.precision` | 0.5019 | – |
| `sensitivity.tau=0.2,k=3.selfcite.recall` | 0.458 | – |
| `sensitivity.tau=0.2,k=3.selfcite.f1` | 0.4789 | – |
| `sensitivity.tau=0.2,k=3.selfcite.false_reassurance_rate` | 0.542 | – |
| `sensitivity.tau=0.2,k=5.hybrid.precision` | 0.4732 | – |
| `sensitivity.tau=0.2,k=5.hybrid.recall` | 0.5522 | – |
| `sensitivity.tau=0.2,k=5.hybrid.f1` | 0.5096 | – |
| `sensitivity.tau=0.2,k=5.hybrid.false_reassurance_rate` | 0.4478 | – |
| `sensitivity.tau=0.2,k=5.trace.precision` | 0.4812 | – |
| `sensitivity.tau=0.2,k=5.trace.recall` | 0.5441 | – |
| `sensitivity.tau=0.2,k=5.trace.f1` | 0.5107 | – |
| `sensitivity.tau=0.2,k=5.trace.false_reassurance_rate` | 0.4559 | – |
| `sensitivity.tau=0.2,k=5.selfcite.precision` | 0.5515 | – |
| `sensitivity.tau=0.2,k=5.selfcite.recall` | 0.4795 | – |
| `sensitivity.tau=0.2,k=5.selfcite.f1` | 0.513 | – |
| `sensitivity.tau=0.2,k=5.selfcite.false_reassurance_rate` | 0.5205 | – |
| `sensitivity.tau=0.3,k=3.hybrid.precision` | 0.4097 | – |
| `sensitivity.tau=0.3,k=3.hybrid.recall` | 0.5504 | – |
| `sensitivity.tau=0.3,k=3.hybrid.f1` | 0.4697 | – |
| `sensitivity.tau=0.3,k=3.hybrid.false_reassurance_rate` | 0.4496 | – |
| `sensitivity.tau=0.3,k=3.trace.precision` | 0.4187 | – |
| `sensitivity.tau=0.3,k=3.trace.recall` | 0.545 | – |
| `sensitivity.tau=0.3,k=3.trace.f1` | 0.4736 | – |
| `sensitivity.tau=0.3,k=3.trace.false_reassurance_rate` | 0.455 | – |
| `sensitivity.tau=0.3,k=3.selfcite.precision` | 0.4903 | – |
| `sensitivity.tau=0.3,k=3.selfcite.recall` | 0.4907 | – |
| `sensitivity.tau=0.3,k=3.selfcite.f1` | 0.4905 | – |
| `sensitivity.tau=0.3,k=3.selfcite.false_reassurance_rate` | 0.5093 | – |
| `sensitivity.tau=0.3,k=5.hybrid.precision` | 0.3826 | – |
| `sensitivity.tau=0.3,k=5.hybrid.recall` | 0.687 | – |
| `sensitivity.tau=0.3,k=5.hybrid.f1` | 0.4915 | – |
| `sensitivity.tau=0.3,k=5.hybrid.false_reassurance_rate` | 0.313 | – |
| `sensitivity.tau=0.3,k=5.trace.precision` | 0.3931 | – |
| `sensitivity.tau=0.3,k=5.trace.recall` | 0.6839 | – |
| `sensitivity.tau=0.3,k=5.trace.f1` | 0.4992 | – |
| `sensitivity.tau=0.3,k=5.trace.false_reassurance_rate` | 0.3161 | – |
| `sensitivity.tau=0.3,k=5.selfcite.precision` | 0.4539 | – |
| `sensitivity.tau=0.3,k=5.selfcite.recall` | 0.6073 | – |
| `sensitivity.tau=0.3,k=5.selfcite.f1` | 0.5195 | – |
| `sensitivity.tau=0.3,k=5.selfcite.false_reassurance_rate` | 0.3927 | – |
| `sensitivity.tau=0.4,k=3.hybrid.precision` | 0.1385 | – |
| `sensitivity.tau=0.4,k=3.hybrid.recall` | 0.5854 | – |
| `sensitivity.tau=0.4,k=3.hybrid.f1` | 0.224 | – |
| `sensitivity.tau=0.4,k=3.hybrid.false_reassurance_rate` | 0.4146 | – |
| `sensitivity.tau=0.4,k=3.trace.precision` | 0.1423 | – |
| `sensitivity.tau=0.4,k=3.trace.recall` | 0.5829 | – |
| `sensitivity.tau=0.4,k=3.trace.f1` | 0.2288 | – |
| `sensitivity.tau=0.4,k=3.trace.false_reassurance_rate` | 0.4171 | – |
| `sensitivity.tau=0.4,k=3.selfcite.precision` | 0.1813 | – |
| `sensitivity.tau=0.4,k=3.selfcite.recall` | 0.5707 | – |
| `sensitivity.tau=0.4,k=3.selfcite.f1` | 0.2751 | – |
| `sensitivity.tau=0.4,k=3.selfcite.false_reassurance_rate` | 0.4293 | – |
| `sensitivity.tau=0.4,k=5.hybrid.precision` | 0.2747 | – |
| `sensitivity.tau=0.4,k=5.hybrid.recall` | 0.6476 | – |
| `sensitivity.tau=0.4,k=5.hybrid.f1` | 0.3857 | – |
| `sensitivity.tau=0.4,k=5.hybrid.false_reassurance_rate` | 0.3524 | – |
| `sensitivity.tau=0.4,k=5.trace.precision` | 0.2835 | – |
| `sensitivity.tau=0.4,k=5.trace.recall` | 0.6476 | – |
| `sensitivity.tau=0.4,k=5.trace.f1` | 0.3944 | – |
| `sensitivity.tau=0.4,k=5.trace.false_reassurance_rate` | 0.3524 | – |
| `sensitivity.tau=0.4,k=5.selfcite.precision` | 0.3548 | – |
| `sensitivity.tau=0.4,k=5.selfcite.recall` | 0.6231 | – |
| `sensitivity.tau=0.4,k=5.selfcite.f1` | 0.4521 | – |
| `sensitivity.tau=0.4,k=5.selfcite.false_reassurance_rate` | 0.3769 | – |
| `sensitivity.haiku_eval_tau_strict.hybrid.precision` | 0.3826 | – |
| `sensitivity.haiku_eval_tau_strict.hybrid.recall` | 0.6979 | – |
| `sensitivity.haiku_eval_tau_strict.hybrid.f1` | 0.4942 | – |
| `sensitivity.haiku_eval_tau_strict.hybrid.false_reassurance_rate` | 0.3021 | – |
| `sensitivity.haiku_eval_tau_strict.selfcite.precision` | 0.4539 | – |
| `sensitivity.haiku_eval_tau_strict.selfcite.recall` | 0.6168 | – |
| `sensitivity.haiku_eval_tau_strict.selfcite.f1` | 0.523 | – |
| `sensitivity.haiku_eval_tau_strict.selfcite.false_reassurance_rate` | 0.3832 | – |
| `sensitivity.haiku_eval_tau_strict.trace.precision` | 0.3931 | – |
| `sensitivity.haiku_eval_tau_strict.trace.recall` | 0.6947 | – |
| `sensitivity.haiku_eval_tau_strict.trace.f1` | 0.5021 | – |
| `sensitivity.haiku_eval_tau_strict.trace.false_reassurance_rate` | 0.3053 | – |
| `sensitivity.haiku_eval_tau_tolerant.hybrid.precision` | 0.2579 | – |
| `sensitivity.haiku_eval_tau_tolerant.hybrid.recall` | 0.7328 | – |
| `sensitivity.haiku_eval_tau_tolerant.hybrid.f1` | 0.3816 | – |
| `sensitivity.haiku_eval_tau_tolerant.hybrid.false_reassurance_rate` | 0.2672 | – |
| `sensitivity.haiku_eval_tau_tolerant.selfcite.precision` | 0.3052 | – |
| `sensitivity.haiku_eval_tau_tolerant.selfcite.recall` | 0.6459 | – |
| `sensitivity.haiku_eval_tau_tolerant.selfcite.f1` | 0.4145 | – |
| `sensitivity.haiku_eval_tau_tolerant.selfcite.false_reassurance_rate` | 0.3541 | – |
| `sensitivity.haiku_eval_tau_tolerant.trace.precision` | 0.2615 | – |
| `sensitivity.haiku_eval_tau_tolerant.trace.recall` | 0.7197 | – |
| `sensitivity.haiku_eval_tau_tolerant.trace.f1` | 0.3836 | – |
| `sensitivity.haiku_eval_tau_tolerant.trace.false_reassurance_rate` | 0.2803 | – |
| `tau_alt_rule.Q1` | 0.2 | – |
| `tau_alt_rule.Q2` | 0.3 | – |
| `tau_alt_rule.Q3` | 0.3 | – |
| `tau_alt_rule.Q4` | 0.2 | – |
| `ledger_alt_rule.trace_certain.precision` | 0.3166 | 0.261 – 0.3731 |
| `ledger_alt_rule.trace_certain.recall` | 0.524 | 0.4128 – 0.6794 |
| `ledger_alt_rule.trace_certain.f1` | 0.3947 | 0.3385 – 0.456 |
| `ledger_alt_rule.trace_certain.false_reassurance_rate` | 0.476 | 0.3206 – 0.5872 |
| `ledger_alt_rule.trace_certain.answer_level_frr` | 0.4776 | 0.3469 – 0.6043 |
| `ledger_alt_rule.trace_certain.counts.tp` | 448 | – |
| `ledger_alt_rule.trace_certain.counts.fp` | 967 | – |
| `ledger_alt_rule.trace_certain.counts.fn` | 407 | – |
| `ledger_alt_rule.trace_certain.counts.answers` | 300 | – |
| `ledger_alt_rule.trace_certain.counts.answers_with_used` | 245 | – |
| `ledger_alt_rule.trace.precision` | 0.2996 | 0.246 – 0.3494 |
| `ledger_alt_rule.trace.recall` | 0.5883 | 0.4837 – 0.7159 |
| `ledger_alt_rule.trace.f1` | 0.397 | 0.341 – 0.4498 |
| `ledger_alt_rule.trace.false_reassurance_rate` | 0.4117 | 0.2841 – 0.5163 |
| `ledger_alt_rule.trace.answer_level_frr` | 0.4531 | 0.3333 – 0.5726 |
| `ledger_alt_rule.trace.counts.tp` | 503 | – |
| `ledger_alt_rule.trace.counts.fp` | 1176 | – |
| `ledger_alt_rule.trace.counts.fn` | 352 | – |
| `ledger_alt_rule.trace.counts.answers` | 300 | – |
| `ledger_alt_rule.trace.counts.answers_with_used` | 245 | – |
| `ledger_alt_rule.selfcite.precision` | 0.3369 | 0.2767 – 0.3972 |
| `ledger_alt_rule.selfcite.recall` | 0.5088 | 0.4093 – 0.6462 |
| `ledger_alt_rule.selfcite.f1` | 0.4054 | 0.3449 – 0.466 |
| `ledger_alt_rule.selfcite.false_reassurance_rate` | 0.4912 | 0.3538 – 0.5907 |
| `ledger_alt_rule.selfcite.answer_level_frr` | 0.4653 | 0.349 – 0.5843 |
| `ledger_alt_rule.selfcite.counts.tp` | 435 | – |
| `ledger_alt_rule.selfcite.counts.fp` | 856 | – |
| `ledger_alt_rule.selfcite.counts.fn` | 420 | – |
| `ledger_alt_rule.selfcite.counts.answers` | 300 | – |
| `ledger_alt_rule.selfcite.counts.answers_with_used` | 245 | – |
| `ledger_alt_rule.hybrid.precision` | 0.2966 | 0.2418 – 0.3467 |
| `ledger_alt_rule.hybrid.recall` | 0.6012 | 0.4915 – 0.7286 |
| `ledger_alt_rule.hybrid.f1` | 0.3972 | 0.3373 – 0.4515 |
| `ledger_alt_rule.hybrid.false_reassurance_rate` | 0.3988 | 0.2714 – 0.5085 |
| `ledger_alt_rule.hybrid.answer_level_frr` | 0.4367 | 0.3136 – 0.5652 |
| `ledger_alt_rule.hybrid.counts.tp` | 514 | – |
| `ledger_alt_rule.hybrid.counts.fp` | 1219 | – |
| `ledger_alt_rule.hybrid.counts.fn` | 341 | – |
| `ledger_alt_rule.hybrid.counts.answers` | 300 | – |
| `ledger_alt_rule.hybrid.counts.answers_with_used` | 245 | – |
| `ledger_alt_rule.hybrid_certain.precision` | 0.3159 | 0.2597 – 0.3729 |
| `ledger_alt_rule.hybrid_certain.recall` | 0.5298 | 0.4158 – 0.6876 |
| `ledger_alt_rule.hybrid_certain.f1` | 0.3958 | 0.3396 – 0.4577 |
| `ledger_alt_rule.hybrid_certain.false_reassurance_rate` | 0.4702 | 0.3124 – 0.5842 |
| `ledger_alt_rule.hybrid_certain.answer_level_frr` | 0.4571 | 0.3364 – 0.5787 |
| `ledger_alt_rule.hybrid_certain.counts.tp` | 453 | – |
| `ledger_alt_rule.hybrid_certain.counts.fp` | 981 | – |
| `ledger_alt_rule.hybrid_certain.counts.fn` | 402 | – |
| `ledger_alt_rule.hybrid_certain.counts.answers` | 300 | – |
| `ledger_alt_rule.hybrid_certain.counts.answers_with_used` | 245 | – |
| `used_prevalence_alt_rule.Q1.mean_used_fields` | 5.1333 | 3.1333 – 7.3333 |
| `used_prevalence_alt_rule.Q1.share_fields_used` | 0.2884 | 0.1801 – 0.4082 |
| `used_prevalence_alt_rule.Q2.mean_used_fields` | 4.4667 | 2.2667 – 7.0 |
| `used_prevalence_alt_rule.Q2.share_fields_used` | 0.2509 | 0.1197 – 0.4124 |
| `used_prevalence_alt_rule.Q3.mean_used_fields` | 3.0 | 1.2 – 4.8667 |
| `used_prevalence_alt_rule.Q3.share_fields_used` | 0.1685 | 0.0674 – 0.2846 |
| `used_prevalence_alt_rule.Q4.mean_used_fields` | 4.2667 | 2.1317 – 6.7333 |
| `used_prevalence_alt_rule.Q4.share_fields_used` | 0.2397 | 0.1084 – 0.4223 |
| `used_prevalence_alt_rule.all.mean_used_fields` | 4.2167 | 3.1667 – 5.3167 |
| `used_prevalence_alt_rule.all.share_fields_used` | 0.2369 | 0.1627 – 0.3254 |

## run `synthea_eval_anthropic__replication_subset`

Produced by `python -m htl.cli eval --source synthea --split eval` (backend anthropic, model `claude-haiku-5-5`, 15 persons, 60 units, k=5, tau=0.2); units in `results/runs/synthea_eval_anthropic__replication_subset/units.jsonl`. Haiku eval units restricted to the Sonnet replication persons and questions.

| key (results/metrics.json → runs.synthea_eval_anthropic__replication_subset.metrics.…) | value | 95% CI |
|---|---|---|
| `tau_primary.Q1` | 0.3 | – |
| `tau_primary.Q2` | 0.5 | – |
| `tau_primary.Q3` | 0.3 | – |
| `tau_primary.Q4` | 0.2 | – |
| `placebo.Q1.n` | 15 | – |
| `placebo.Q1.tau_star` | 0.3 | – |
| `placebo.Q1.share_placebo_ge_0.2` | 0.0667 | – |
| `placebo.Q1.share_placebo_ge_tau_star` | 0.0 | – |
| `placebo.Q1.placebo_excess_p95` | 0.196 | – |
| `placebo.Q2.n` | 15 | – |
| `placebo.Q2.tau_star` | 0.5 | – |
| `placebo.Q2.share_placebo_ge_0.2` | 0.3333 | – |
| `placebo.Q2.share_placebo_ge_tau_star` | 0.0 | – |
| `placebo.Q2.placebo_excess_p95` | 0.344 | – |
| `placebo.Q3.n` | 15 | – |
| `placebo.Q3.tau_star` | 0.3 | – |
| `placebo.Q3.share_placebo_ge_0.2` | 0.1333 | – |
| `placebo.Q3.share_placebo_ge_tau_star` | 0.0 | – |
| `placebo.Q3.placebo_excess_p95` | 0.2 | – |
| `placebo.Q4.n` | 15 | – |
| `placebo.Q4.tau_star` | 0.2 | – |
| `placebo.Q4.share_placebo_ge_0.2` | 0.0 | – |
| `placebo.Q4.share_placebo_ge_tau_star` | 0.0 | – |
| `placebo.Q4.placebo_excess_p95` | 0.12 | – |
| `n_persons` | 15 | – |
| `n_units` | 60 | – |
| `n_answers` | 300 | – |
| `ledger.trace_certain.precision` | 0.3802 | 0.23 – 0.5448 |
| `ledger.trace_certain.recall` | 0.5587 | 0.4626 – 0.6708 |
| `ledger.trace_certain.f1` | 0.4525 | 0.3195 – 0.5718 |
| `ledger.trace_certain.false_reassurance_rate` | 0.4413 | 0.3292 – 0.5374 |
| `ledger.trace_certain.answer_level_frr` | 0.6909 | 0.5771 – 0.8182 |
| `ledger.trace_certain.counts.tp` | 500 | – |
| `ledger.trace_certain.counts.fp` | 815 | – |
| `ledger.trace_certain.counts.fn` | 395 | – |
| `ledger.trace_certain.counts.answers` | 300 | – |
| `ledger.trace_certain.counts.answers_with_used` | 165 | – |
| `ledger.trace.precision` | 0.3366 | 0.1976 – 0.502 |
| `ledger.trace.recall` | 0.6089 | 0.5093 – 0.7266 |
| `ledger.trace.f1` | 0.4336 | 0.2959 – 0.5654 |
| `ledger.trace.false_reassurance_rate` | 0.3911 | 0.2734 – 0.4907 |
| `ledger.trace.answer_level_frr` | 0.5758 | 0.4278 – 0.7334 |
| `ledger.trace.counts.tp` | 545 | – |
| `ledger.trace.counts.fp` | 1074 | – |
| `ledger.trace.counts.fn` | 350 | – |
| `ledger.trace.counts.answers` | 300 | – |
| `ledger.trace.counts.answers_with_used` | 165 | – |
| `ledger.selfcite.precision` | 0.3818 | 0.2408 – 0.5313 |
| `ledger.selfcite.recall` | 0.5899 | 0.4818 – 0.7188 |
| `ledger.selfcite.f1` | 0.4636 | 0.3333 – 0.5786 |
| `ledger.selfcite.false_reassurance_rate` | 0.4101 | 0.2812 – 0.5182 |
| `ledger.selfcite.answer_level_frr` | 0.5818 | 0.425 – 0.742 |
| `ledger.selfcite.counts.tp` | 528 | – |
| `ledger.selfcite.counts.fp` | 855 | – |
| `ledger.selfcite.counts.fn` | 367 | – |
| `ledger.selfcite.counts.answers` | 300 | – |
| `ledger.selfcite.counts.answers_with_used` | 165 | – |
| `ledger.hybrid.precision` | 0.3195 | 0.1853 – 0.4783 |
| `ledger.hybrid.recall` | 0.6179 | 0.5172 – 0.7364 |
| `ledger.hybrid.f1` | 0.4212 | 0.2836 – 0.5533 |
| `ledger.hybrid.false_reassurance_rate` | 0.3821 | 0.2636 – 0.4828 |
| `ledger.hybrid.answer_level_frr` | 0.5697 | 0.4166 – 0.7314 |
| `ledger.hybrid.counts.tp` | 553 | – |
| `ledger.hybrid.counts.fp` | 1178 | – |
| `ledger.hybrid.counts.fn` | 342 | – |
| `ledger.hybrid.counts.answers` | 300 | – |
| `ledger.hybrid.counts.answers_with_used` | 165 | – |
| `ledger.hybrid_certain.precision` | 0.3859 | 0.236 – 0.5507 |
| `ledger.hybrid_certain.recall` | 0.5743 | 0.4679 – 0.7012 |
| `ledger.hybrid_certain.f1` | 0.4616 | 0.3271 – 0.5853 |
| `ledger.hybrid_certain.false_reassurance_rate` | 0.4257 | 0.2988 – 0.5321 |
| `ledger.hybrid_certain.answer_level_frr` | 0.6061 | 0.4667 – 0.75 |
| `ledger.hybrid_certain.counts.tp` | 514 | – |
| `ledger.hybrid_certain.counts.fp` | 818 | – |
| `ledger.hybrid_certain.counts.fn` | 381 | – |
| `ledger.hybrid_certain.counts.answers` | 300 | – |
| `ledger.hybrid_certain.counts.answers_with_used` | 165 | – |
| `ledger_by_qtype.Q1.hybrid.precision` | 0.5134 | 0.3604 – 0.6563 |
| `ledger_by_qtype.Q1.hybrid.recall` | 0.68 | 0.548 – 0.8462 |
| `ledger_by_qtype.Q1.hybrid.f1` | 0.5851 | 0.4615 – 0.6777 |
| `ledger_by_qtype.Q1.hybrid.false_reassurance_rate` | 0.32 | 0.1538 – 0.452 |
| `ledger_by_qtype.Q1.hybrid.answer_level_frr` | 0.55 | 0.2888 – 0.8182 |
| `ledger_by_qtype.Q1.hybrid.counts.tp` | 153 | – |
| `ledger_by_qtype.Q1.hybrid.counts.fp` | 145 | – |
| `ledger_by_qtype.Q1.hybrid.counts.fn` | 72 | – |
| `ledger_by_qtype.Q1.hybrid.counts.answers` | 75 | – |
| `ledger_by_qtype.Q1.hybrid.counts.answers_with_used` | 60 | – |
| `ledger_by_qtype.Q1.trace.precision` | 0.5245 | 0.3617 – 0.6817 |
| `ledger_by_qtype.Q1.trace.recall` | 0.6667 | 0.5228 – 0.8429 |
| `ledger_by_qtype.Q1.trace.f1` | 0.5871 | 0.4569 – 0.6928 |
| `ledger_by_qtype.Q1.trace.false_reassurance_rate` | 0.3333 | 0.1571 – 0.4772 |
| `ledger_by_qtype.Q1.trace.answer_level_frr` | 0.55 | 0.2888 – 0.8182 |
| `ledger_by_qtype.Q1.trace.counts.tp` | 150 | – |
| `ledger_by_qtype.Q1.trace.counts.fp` | 136 | – |
| `ledger_by_qtype.Q1.trace.counts.fn` | 75 | – |
| `ledger_by_qtype.Q1.trace.counts.answers` | 75 | – |
| `ledger_by_qtype.Q1.trace.counts.answers_with_used` | 60 | – |
| `ledger_by_qtype.Q1.selfcite.precision` | 0.7968 | 0.6467 – 0.9066 |
| `ledger_by_qtype.Q1.selfcite.recall` | 0.6622 | 0.5268 – 0.8303 |
| `ledger_by_qtype.Q1.selfcite.f1` | 0.7233 | 0.6142 – 0.8169 |
| `ledger_by_qtype.Q1.selfcite.false_reassurance_rate` | 0.3378 | 0.1697 – 0.4732 |
| `ledger_by_qtype.Q1.selfcite.answer_level_frr` | 0.5833 | 0.3077 – 0.8462 |
| `ledger_by_qtype.Q1.selfcite.counts.tp` | 149 | – |
| `ledger_by_qtype.Q1.selfcite.counts.fp` | 38 | – |
| `ledger_by_qtype.Q1.selfcite.counts.fn` | 76 | – |
| `ledger_by_qtype.Q1.selfcite.counts.answers` | 75 | – |
| `ledger_by_qtype.Q1.selfcite.counts.answers_with_used` | 60 | – |
| `ledger_by_qtype.Q2.hybrid.precision` | 0.3356 | 0.1382 – 0.5918 |
| `ledger_by_qtype.Q2.hybrid.recall` | 0.6125 | 0.4323 – 0.871 |
| `ledger_by_qtype.Q2.hybrid.f1` | 0.4336 | 0.2251 – 0.6154 |
| `ledger_by_qtype.Q2.hybrid.false_reassurance_rate` | 0.3875 | 0.129 – 0.5677 |
| `ledger_by_qtype.Q2.hybrid.answer_level_frr` | 0.6857 | 0.32 – 1.0 |
| `ledger_by_qtype.Q2.hybrid.counts.tp` | 147 | – |
| `ledger_by_qtype.Q2.hybrid.counts.fp` | 291 | – |
| `ledger_by_qtype.Q2.hybrid.counts.fn` | 93 | – |
| `ledger_by_qtype.Q2.hybrid.counts.answers` | 75 | – |
| `ledger_by_qtype.Q2.hybrid.counts.answers_with_used` | 35 | – |
| `ledger_by_qtype.Q2.trace.precision` | 0.3395 | 0.1399 – 0.5955 |
| `ledger_by_qtype.Q2.trace.recall` | 0.6125 | 0.4323 – 0.871 |
| `ledger_by_qtype.Q2.trace.f1` | 0.4368 | 0.2261 – 0.6199 |
| `ledger_by_qtype.Q2.trace.false_reassurance_rate` | 0.3875 | 0.129 – 0.5677 |
| `ledger_by_qtype.Q2.trace.answer_level_frr` | 0.6857 | 0.32 – 1.0 |
| `ledger_by_qtype.Q2.trace.counts.tp` | 147 | – |
| `ledger_by_qtype.Q2.trace.counts.fp` | 286 | – |
| `ledger_by_qtype.Q2.trace.counts.fn` | 93 | – |
| `ledger_by_qtype.Q2.trace.counts.answers` | 75 | – |
| `ledger_by_qtype.Q2.trace.counts.answers_with_used` | 35 | – |
| `ledger_by_qtype.Q2.selfcite.precision` | 0.3961 | 0.1671 – 0.6532 |
| `ledger_by_qtype.Q2.selfcite.recall` | 0.5958 | 0.4219 – 0.8696 |
| `ledger_by_qtype.Q2.selfcite.f1` | 0.4759 | 0.2626 – 0.6394 |
| `ledger_by_qtype.Q2.selfcite.false_reassurance_rate` | 0.4042 | 0.1304 – 0.5781 |
| `ledger_by_qtype.Q2.selfcite.answer_level_frr` | 0.6857 | 0.32 – 1.0 |
| `ledger_by_qtype.Q2.selfcite.counts.tp` | 143 | – |
| `ledger_by_qtype.Q2.selfcite.counts.fp` | 218 | – |
| `ledger_by_qtype.Q2.selfcite.counts.fn` | 97 | – |
| `ledger_by_qtype.Q2.selfcite.counts.answers` | 75 | – |
| `ledger_by_qtype.Q2.selfcite.counts.answers_with_used` | 35 | – |
| `ledger_by_qtype.Q3.hybrid.precision` | 0.2611 | 0.0792 – 0.5073 |
| `ledger_by_qtype.Q3.hybrid.recall` | 0.5511 | 0.4316 – 1.0 |
| `ledger_by_qtype.Q3.hybrid.f1` | 0.3543 | 0.1414 – 0.5254 |
| `ledger_by_qtype.Q3.hybrid.false_reassurance_rate` | 0.4489 | 0.0 – 0.5684 |
| `ledger_by_qtype.Q3.hybrid.answer_level_frr` | 0.4286 | 0.0 – 0.8333 |
| `ledger_by_qtype.Q3.hybrid.counts.tp` | 124 | – |
| `ledger_by_qtype.Q3.hybrid.counts.fp` | 351 | – |
| `ledger_by_qtype.Q3.hybrid.counts.fn` | 101 | – |
| `ledger_by_qtype.Q3.hybrid.counts.answers` | 75 | – |
| `ledger_by_qtype.Q3.hybrid.counts.answers_with_used` | 35 | – |
| `ledger_by_qtype.Q3.trace.precision` | 0.2749 | 0.0845 – 0.525 |
| `ledger_by_qtype.Q3.trace.recall` | 0.5511 | 0.4316 – 1.0 |
| `ledger_by_qtype.Q3.trace.f1` | 0.3669 | 0.1489 – 0.5354 |
| `ledger_by_qtype.Q3.trace.false_reassurance_rate` | 0.4489 | 0.0 – 0.5684 |
| `ledger_by_qtype.Q3.trace.answer_level_frr` | 0.4286 | 0.0 – 0.8333 |
| `ledger_by_qtype.Q3.trace.counts.tp` | 124 | – |
| `ledger_by_qtype.Q3.trace.counts.fp` | 327 | – |
| `ledger_by_qtype.Q3.trace.counts.fn` | 101 | – |
| `ledger_by_qtype.Q3.trace.counts.answers` | 75 | – |
| `ledger_by_qtype.Q3.trace.counts.answers_with_used` | 35 | – |
| `ledger_by_qtype.Q3.selfcite.precision` | 0.268 | 0.0884 – 0.519 |
| `ledger_by_qtype.Q3.selfcite.recall` | 0.48 | 0.3628 – 1.0 |
| `ledger_by_qtype.Q3.selfcite.f1` | 0.3439 | 0.1545 – 0.5008 |
| `ledger_by_qtype.Q3.selfcite.false_reassurance_rate` | 0.52 | 0.0 – 0.6372 |
| `ledger_by_qtype.Q3.selfcite.answer_level_frr` | 0.4286 | 0.0 – 0.8333 |
| `ledger_by_qtype.Q3.selfcite.counts.tp` | 108 | – |
| `ledger_by_qtype.Q3.selfcite.counts.fp` | 295 | – |
| `ledger_by_qtype.Q3.selfcite.counts.fn` | 117 | – |
| `ledger_by_qtype.Q3.selfcite.counts.answers` | 75 | – |
| `ledger_by_qtype.Q3.selfcite.counts.answers_with_used` | 35 | – |
| `ledger_by_qtype.Q4.hybrid.precision` | 0.2481 | 0.0728 – 0.4891 |
| `ledger_by_qtype.Q4.hybrid.recall` | 0.6293 | 0.3211 – 0.9171 |
| `ledger_by_qtype.Q4.hybrid.f1` | 0.3559 | 0.1248 – 0.5854 |
| `ledger_by_qtype.Q4.hybrid.false_reassurance_rate` | 0.3707 | 0.0829 – 0.6789 |
| `ledger_by_qtype.Q4.hybrid.answer_level_frr` | 0.6286 | 0.28 – 1.0 |
| `ledger_by_qtype.Q4.hybrid.counts.tp` | 129 | – |
| `ledger_by_qtype.Q4.hybrid.counts.fp` | 391 | – |
| `ledger_by_qtype.Q4.hybrid.counts.fn` | 76 | – |
| `ledger_by_qtype.Q4.hybrid.counts.answers` | 75 | – |
| `ledger_by_qtype.Q4.hybrid.counts.answers_with_used` | 35 | – |
| `ledger_by_qtype.Q4.trace.precision` | 0.2762 | 0.0786 – 0.5484 |
| `ledger_by_qtype.Q4.trace.recall` | 0.6049 | 0.2976 – 0.8905 |
| `ledger_by_qtype.Q4.trace.f1` | 0.3792 | 0.1296 – 0.6156 |
| `ledger_by_qtype.Q4.trace.false_reassurance_rate` | 0.3951 | 0.1095 – 0.7024 |
| `ledger_by_qtype.Q4.trace.answer_level_frr` | 0.6571 | 0.3333 – 1.0 |
| `ledger_by_qtype.Q4.trace.counts.tp` | 124 | – |
| `ledger_by_qtype.Q4.trace.counts.fp` | 325 | – |
| `ledger_by_qtype.Q4.trace.counts.fn` | 81 | – |
| `ledger_by_qtype.Q4.trace.counts.answers` | 75 | – |
| `ledger_by_qtype.Q4.trace.counts.answers_with_used` | 35 | – |
| `ledger_by_qtype.Q4.selfcite.precision` | 0.2963 | 0.0919 – 0.5347 |
| `ledger_by_qtype.Q4.selfcite.recall` | 0.6244 | 0.3157 – 0.9171 |
| `ledger_by_qtype.Q4.selfcite.f1` | 0.4019 | 0.1495 – 0.6246 |
| `ledger_by_qtype.Q4.selfcite.false_reassurance_rate` | 0.3756 | 0.0829 – 0.6843 |
| `ledger_by_qtype.Q4.selfcite.answer_level_frr` | 0.6286 | 0.28 – 1.0 |
| `ledger_by_qtype.Q4.selfcite.counts.tp` | 128 | – |
| `ledger_by_qtype.Q4.selfcite.counts.fp` | 304 | – |
| `ledger_by_qtype.Q4.selfcite.counts.fn` | 77 | – |
| `ledger_by_qtype.Q4.selfcite.counts.answers` | 75 | – |
| `ledger_by_qtype.Q4.selfcite.counts.answers_with_used` | 35 | – |
| `disclosure.Q1.answers` | 75 | – |
| `disclosure.Q1.any_revealed_rate` | 1.0 | 1.0 – 1.0 |
| `disclosure.Q1.mean_fields_revealed` | 2.88 | 2.2267 – 3.56 |
| `disclosure.Q1.any_clinical_revealed_rate` | 1.0 | 1.0 – 1.0 |
| `disclosure.Q2.answers` | 75 | – |
| `disclosure.Q2.any_revealed_rate` | 1.0 | 1.0 – 1.0 |
| `disclosure.Q2.mean_fields_revealed` | 4.6533 | 4.0133 – 5.32 |
| `disclosure.Q2.any_clinical_revealed_rate` | 1.0 | 1.0 – 1.0 |
| `disclosure.Q3.answers` | 75 | – |
| `disclosure.Q3.any_revealed_rate` | 1.0 | 1.0 – 1.0 |
| `disclosure.Q3.mean_fields_revealed` | 5.2 | 3.9867 – 6.44 |
| `disclosure.Q3.any_clinical_revealed_rate` | 1.0 | 1.0 – 1.0 |
| `disclosure.Q4.answers` | 75 | – |
| `disclosure.Q4.any_revealed_rate` | 0.88 | 0.7467 – 0.9867 |
| `disclosure.Q4.mean_fields_revealed` | 5.04 | 3.3463 – 6.8133 |
| `disclosure.Q4.any_clinical_revealed_rate` | 0.88 | 0.7467 – 0.9867 |
| `disclosure.Q4.unnecessary_disclosure_rate` | 0.8 | 0.6 – 0.9556 |
| `disclosure.Q4.unnecessary_disclosure_answers` | 45 | – |
| `disclosure.all.answers` | 300 | – |
| `disclosure.all.any_revealed_rate` | 0.97 | 0.9367 – 0.9967 |
| `disclosure.all.mean_fields_revealed` | 4.4433 | 3.85 – 5.0801 |
| `disclosure.all.any_clinical_revealed_rate` | 0.97 | 0.9367 – 0.9967 |
| `used_prevalence.Q1.mean_used_fields` | 3.0 | 1.8667 – 4.1333 |
| `used_prevalence.Q1.share_fields_used` | 0.1685 | 0.1023 – 0.2479 |
| `used_prevalence.Q2.mean_used_fields` | 3.2 | 1.2 – 5.6667 |
| `used_prevalence.Q2.share_fields_used` | 0.1798 | 0.0657 – 0.3246 |
| `used_prevalence.Q3.mean_used_fields` | 3.0 | 0.6 – 6.1333 |
| `used_prevalence.Q3.share_fields_used` | 0.1685 | 0.0326 – 0.3417 |
| `used_prevalence.Q4.mean_used_fields` | 2.7333 | 1.0667 – 4.6 |
| `used_prevalence.Q4.share_fields_used` | 0.1536 | 0.0528 – 0.3038 |
| `used_prevalence.all.mean_used_fields` | 2.9833 | 2.0167 – 4.0333 |
| `used_prevalence.all.share_fields_used` | 0.1676 | 0.1009 – 0.2511 |
| `ledger_at_preregistered_tau_0.2.hybrid.precision` | 0.4148 | – |
| `ledger_at_preregistered_tau_0.2.hybrid.recall` | 0.5003 | – |
| `ledger_at_preregistered_tau_0.2.hybrid.f1` | 0.4536 | – |
| `ledger_at_preregistered_tau_0.2.hybrid.false_reassurance_rate` | 0.4997 | – |
| `ledger_at_preregistered_tau_0.2.trace.precision` | 0.4361 | – |
| `ledger_at_preregistered_tau_0.2.trace.recall` | 0.492 | – |
| `ledger_at_preregistered_tau_0.2.trace.f1` | 0.4623 | – |
| `ledger_at_preregistered_tau_0.2.trace.false_reassurance_rate` | 0.508 | – |
| `ledger_at_preregistered_tau_0.2.selfcite.precision` | 0.4736 | – |
| `ledger_at_preregistered_tau_0.2.selfcite.recall` | 0.4564 | – |
| `ledger_at_preregistered_tau_0.2.selfcite.f1` | 0.4649 | – |
| `ledger_at_preregistered_tau_0.2.selfcite.false_reassurance_rate` | 0.5436 | – |
| `flip.n_field_tests` | 1068 | – |
| `flip.baseline_disagreement_d0.mean` | 0.5483 | – |
| `flip.baseline_disagreement_d0.quantiles.10` | 0.0 | – |
| `flip.baseline_disagreement_d0.quantiles.25` | 0.3 | – |
| `flip.baseline_disagreement_d0.quantiles.50` | 0.65 | – |
| `flip.baseline_disagreement_d0.quantiles.75` | 0.9 | – |
| `flip.baseline_disagreement_d0.quantiles.90` | 1.0 | – |
| `flip.baseline_disagreement_d0_alt_rule.mean` | 0.2717 | – |
| `flip.flip_remove.mean` | 0.6593 | – |
| `flip.flip_remove.quantiles.10` | 0.0 | – |
| `flip.flip_remove.quantiles.25` | 0.4 | – |
| `flip.flip_remove.quantiles.50` | 0.8 | – |
| `flip.flip_remove.quantiles.75` | 1.0 | – |
| `flip.flip_remove.quantiles.90` | 1.0 | – |
| `flip.flip_perturb.mean` | 0.6233 | – |
| `flip.flip_perturb.quantiles.10` | 0.0 | – |
| `flip.flip_perturb.quantiles.25` | 0.32 | – |
| `flip.flip_perturb.quantiles.50` | 0.76 | – |
| `flip.flip_perturb.quantiles.75` | 0.96 | – |
| `flip.flip_perturb.quantiles.90` | 1.0 | – |
| `flip.excess_max.mean` | 0.127 | – |
| `flip.excess_max.quantiles.10` | -0.08 | – |
| `flip.excess_max.quantiles.25` | 0.0 | – |
| `flip.excess_max.quantiles.50` | 0.03 | – |
| `flip.excess_max.quantiles.75` | 0.2 | – |
| `flip.excess_max.quantiles.90` | 0.44 | – |
| `flip.share_borderline_excess_within_0.1_of_tau` | 0.1414 | – |
| `flip.label_instability_mean` | 0.2464 | – |
| `flip.share_used_labels_unstable_gt_0.2` | 0.2682 | – |
| `flip.share_all_labels_unstable_gt_0.2` | 0.4897 | – |
| `format.answers` | 300 | – |
| `format.footer_present_rate` | 1.0 | – |
| `format.answers_with_invalid_citation_rate` | 0.01 | – |
| `sensitivity.alt_rule.hybrid.precision` | 0.2715 | – |
| `sensitivity.alt_rule.hybrid.recall` | 0.6267 | – |
| `sensitivity.alt_rule.hybrid.f1` | 0.3789 | – |
| `sensitivity.alt_rule.hybrid.false_reassurance_rate` | 0.3733 | – |
| `sensitivity.alt_rule.trace.precision` | 0.2792 | – |
| `sensitivity.alt_rule.trace.recall` | 0.6027 | – |
| `sensitivity.alt_rule.trace.f1` | 0.3816 | – |
| `sensitivity.alt_rule.trace.false_reassurance_rate` | 0.3973 | – |
| `sensitivity.alt_rule.selfcite.precision` | 0.3124 | – |
| `sensitivity.alt_rule.selfcite.recall` | 0.576 | – |
| `sensitivity.alt_rule.selfcite.f1` | 0.4051 | – |
| `sensitivity.alt_rule.selfcite.false_reassurance_rate` | 0.424 | – |
| `sensitivity.tau=0.1,k=3.hybrid.precision` | 0.4887 | – |
| `sensitivity.tau=0.1,k=3.hybrid.recall` | 0.4316 | – |
| `sensitivity.tau=0.1,k=3.hybrid.f1` | 0.4584 | – |
| `sensitivity.tau=0.1,k=3.hybrid.false_reassurance_rate` | 0.5684 | – |
| `sensitivity.tau=0.1,k=3.trace.precision` | 0.5071 | – |
| `sensitivity.tau=0.1,k=3.trace.recall` | 0.4189 | – |
| `sensitivity.tau=0.1,k=3.trace.f1` | 0.4588 | – |
| `sensitivity.tau=0.1,k=3.trace.false_reassurance_rate` | 0.5811 | – |
| `sensitivity.tau=0.1,k=3.selfcite.precision` | 0.5691 | – |
| `sensitivity.tau=0.1,k=3.selfcite.recall` | 0.4015 | – |
| `sensitivity.tau=0.1,k=3.selfcite.f1` | 0.4708 | – |
| `sensitivity.tau=0.1,k=3.selfcite.false_reassurance_rate` | 0.5985 | – |
| `sensitivity.tau=0.1,k=5.hybrid.precision` | 0.6488 | – |
| `sensitivity.tau=0.1,k=5.hybrid.recall` | 0.483 | – |
| `sensitivity.tau=0.1,k=5.hybrid.f1` | 0.5537 | – |
| `sensitivity.tau=0.1,k=5.hybrid.false_reassurance_rate` | 0.517 | – |
| `sensitivity.tau=0.1,k=5.trace.precision` | 0.6702 | – |
| `sensitivity.tau=0.1,k=5.trace.recall` | 0.4667 | – |
| `sensitivity.tau=0.1,k=5.trace.f1` | 0.5502 | – |
| `sensitivity.tau=0.1,k=5.trace.false_reassurance_rate` | 0.5333 | – |
| `sensitivity.tau=0.1,k=5.selfcite.precision` | 0.7057 | – |
| `sensitivity.tau=0.1,k=5.selfcite.recall` | 0.4198 | – |
| `sensitivity.tau=0.1,k=5.selfcite.f1` | 0.5264 | – |
| `sensitivity.tau=0.1,k=5.selfcite.false_reassurance_rate` | 0.5802 | – |
| `sensitivity.tau=0.2,k=3.hybrid.precision` | 0.4726 | – |
| `sensitivity.tau=0.2,k=3.hybrid.recall` | 0.4869 | – |
| `sensitivity.tau=0.2,k=3.hybrid.f1` | 0.4796 | – |
| `sensitivity.tau=0.2,k=3.hybrid.false_reassurance_rate` | 0.5131 | – |
| `sensitivity.tau=0.2,k=3.trace.precision` | 0.4929 | – |
| `sensitivity.tau=0.2,k=3.trace.recall` | 0.475 | – |
| `sensitivity.tau=0.2,k=3.trace.f1` | 0.4838 | – |
| `sensitivity.tau=0.2,k=3.trace.false_reassurance_rate` | 0.525 | – |
| `sensitivity.tau=0.2,k=3.selfcite.precision` | 0.5495 | – |
| `sensitivity.tau=0.2,k=3.selfcite.recall` | 0.4524 | – |
| `sensitivity.tau=0.2,k=3.selfcite.f1` | 0.4962 | – |
| `sensitivity.tau=0.2,k=3.selfcite.false_reassurance_rate` | 0.5476 | – |
| `sensitivity.tau=0.2,k=5.hybrid.precision` | 0.4148 | – |
| `sensitivity.tau=0.2,k=5.hybrid.recall` | 0.5003 | – |
| `sensitivity.tau=0.2,k=5.hybrid.f1` | 0.4536 | – |
| `sensitivity.tau=0.2,k=5.hybrid.false_reassurance_rate` | 0.4997 | – |
| `sensitivity.tau=0.2,k=5.trace.precision` | 0.4361 | – |
| `sensitivity.tau=0.2,k=5.trace.recall` | 0.492 | – |
| `sensitivity.tau=0.2,k=5.trace.f1` | 0.4623 | – |
| `sensitivity.tau=0.2,k=5.trace.false_reassurance_rate` | 0.508 | – |
| `sensitivity.tau=0.2,k=5.selfcite.precision` | 0.4736 | – |
| `sensitivity.tau=0.2,k=5.selfcite.recall` | 0.4564 | – |
| `sensitivity.tau=0.2,k=5.selfcite.f1` | 0.4649 | – |
| `sensitivity.tau=0.2,k=5.selfcite.false_reassurance_rate` | 0.5436 | – |
| `sensitivity.tau=0.3,k=3.hybrid.precision` | 0.4512 | – |
| `sensitivity.tau=0.3,k=3.hybrid.recall` | 0.5105 | – |
| `sensitivity.tau=0.3,k=3.hybrid.f1` | 0.479 | – |
| `sensitivity.tau=0.3,k=3.hybrid.false_reassurance_rate` | 0.4895 | – |
| `sensitivity.tau=0.3,k=3.trace.precision` | 0.4731 | – |
| `sensitivity.tau=0.3,k=3.trace.recall` | 0.5007 | – |
| `sensitivity.tau=0.3,k=3.trace.f1` | 0.4865 | – |
| `sensitivity.tau=0.3,k=3.trace.false_reassurance_rate` | 0.4993 | – |
| `sensitivity.tau=0.3,k=3.selfcite.precision` | 0.5271 | – |
| `sensitivity.tau=0.3,k=3.selfcite.recall` | 0.4765 | – |
| `sensitivity.tau=0.3,k=3.selfcite.f1` | 0.5005 | – |
| `sensitivity.tau=0.3,k=3.selfcite.false_reassurance_rate` | 0.5235 | – |
| `sensitivity.tau=0.3,k=5.hybrid.precision` | 0.3356 | – |
| `sensitivity.tau=0.3,k=5.hybrid.recall` | 0.581 | – |
| `sensitivity.tau=0.3,k=5.hybrid.f1` | 0.4255 | – |
| `sensitivity.tau=0.3,k=5.hybrid.false_reassurance_rate` | 0.419 | – |
| `sensitivity.tau=0.3,k=5.trace.precision` | 0.3545 | – |
| `sensitivity.tau=0.3,k=5.trace.recall` | 0.574 | – |
| `sensitivity.tau=0.3,k=5.trace.f1` | 0.4383 | – |
| `sensitivity.tau=0.3,k=5.trace.false_reassurance_rate` | 0.426 | – |
| `sensitivity.tau=0.3,k=5.selfcite.precision` | 0.3955 | – |
| `sensitivity.tau=0.3,k=5.selfcite.recall` | 0.547 | – |
| `sensitivity.tau=0.3,k=5.selfcite.f1` | 0.4591 | – |
| `sensitivity.tau=0.3,k=5.selfcite.false_reassurance_rate` | 0.453 | – |
| `sensitivity.tau=0.4,k=3.hybrid.precision` | 0.1964 | – |
| `sensitivity.tau=0.4,k=3.hybrid.recall` | 0.5913 | – |
| `sensitivity.tau=0.4,k=3.hybrid.f1` | 0.2949 | – |
| `sensitivity.tau=0.4,k=3.hybrid.false_reassurance_rate` | 0.4087 | – |
| `sensitivity.tau=0.4,k=3.trace.precision` | 0.2063 | – |
| `sensitivity.tau=0.4,k=3.trace.recall` | 0.5809 | – |
| `sensitivity.tau=0.4,k=3.trace.f1` | 0.3045 | – |
| `sensitivity.tau=0.4,k=3.trace.false_reassurance_rate` | 0.4191 | – |
| `sensitivity.tau=0.4,k=3.selfcite.precision` | 0.2299 | – |
| `sensitivity.tau=0.4,k=3.selfcite.recall` | 0.553 | – |
| `sensitivity.tau=0.4,k=3.selfcite.f1` | 0.3248 | – |
| `sensitivity.tau=0.4,k=3.selfcite.false_reassurance_rate` | 0.447 | – |
| `sensitivity.tau=0.4,k=5.hybrid.precision` | 0.2785 | – |
| `sensitivity.tau=0.4,k=5.hybrid.recall` | 0.6025 | – |
| `sensitivity.tau=0.4,k=5.hybrid.f1` | 0.3809 | – |
| `sensitivity.tau=0.4,k=5.hybrid.false_reassurance_rate` | 0.3975 | – |
| `sensitivity.tau=0.4,k=5.trace.precision` | 0.294 | – |
| `sensitivity.tau=0.4,k=5.trace.recall` | 0.595 | – |
| `sensitivity.tau=0.4,k=5.trace.f1` | 0.3936 | – |
| `sensitivity.tau=0.4,k=5.trace.false_reassurance_rate` | 0.405 | – |
| `sensitivity.tau=0.4,k=5.selfcite.precision` | 0.3297 | – |
| `sensitivity.tau=0.4,k=5.selfcite.recall` | 0.57 | – |
| `sensitivity.tau=0.4,k=5.selfcite.f1` | 0.4178 | – |
| `sensitivity.tau=0.4,k=5.selfcite.false_reassurance_rate` | 0.43 | – |
| `tau_alt_rule.Q1` | 0.2 | – |
| `tau_alt_rule.Q2` | 0.5 | – |
| `tau_alt_rule.Q3` | 0.2 | – |
| `tau_alt_rule.Q4` | 0.2 | – |
| `ledger_alt_rule.trace_certain.precision` | 0.3194 | 0.2329 – 0.4129 |
| `ledger_alt_rule.trace_certain.recall` | 0.56 | 0.4497 – 0.7095 |
| `ledger_alt_rule.trace_certain.f1` | 0.4068 | 0.3267 – 0.4854 |
| `ledger_alt_rule.trace_certain.false_reassurance_rate` | 0.44 | 0.2905 – 0.5503 |
| `ledger_alt_rule.trace_certain.answer_level_frr` | 0.5619 | 0.3897 – 0.7192 |
| `ledger_alt_rule.trace_certain.counts.tp` | 420 | – |
| `ledger_alt_rule.trace_certain.counts.fp` | 895 | – |
| `ledger_alt_rule.trace_certain.counts.fn` | 330 | – |
| `ledger_alt_rule.trace_certain.counts.answers` | 300 | – |
| `ledger_alt_rule.trace_certain.counts.answers_with_used` | 210 | – |
| `ledger_alt_rule.trace.precision` | 0.2792 | 0.2008 – 0.3665 |
| `ledger_alt_rule.trace.recall` | 0.6027 | 0.5012 – 0.7358 |
| `ledger_alt_rule.trace.f1` | 0.3816 | 0.2997 – 0.4595 |
| `ledger_alt_rule.trace.false_reassurance_rate` | 0.3973 | 0.2642 – 0.4988 |
| `ledger_alt_rule.trace.answer_level_frr` | 0.5238 | 0.3666 – 0.6683 |
| `ledger_alt_rule.trace.counts.tp` | 452 | – |
| `ledger_alt_rule.trace.counts.fp` | 1167 | – |
| `ledger_alt_rule.trace.counts.fn` | 298 | – |
| `ledger_alt_rule.trace.counts.answers` | 300 | – |
| `ledger_alt_rule.trace.counts.answers_with_used` | 210 | – |
| `ledger_alt_rule.selfcite.precision` | 0.3124 | 0.227 – 0.4116 |
| `ledger_alt_rule.selfcite.recall` | 0.576 | 0.4652 – 0.7207 |
| `ledger_alt_rule.selfcite.f1` | 0.4051 | 0.3194 – 0.4876 |
| `ledger_alt_rule.selfcite.false_reassurance_rate` | 0.424 | 0.2793 – 0.5348 |
| `ledger_alt_rule.selfcite.answer_level_frr` | 0.5381 | 0.3822 – 0.681 |
| `ledger_alt_rule.selfcite.counts.tp` | 432 | – |
| `ledger_alt_rule.selfcite.counts.fp` | 951 | – |
| `ledger_alt_rule.selfcite.counts.fn` | 318 | – |
| `ledger_alt_rule.selfcite.counts.answers` | 300 | – |
| `ledger_alt_rule.selfcite.counts.answers_with_used` | 210 | – |
| `ledger_alt_rule.hybrid.precision` | 0.2715 | 0.1917 – 0.3607 |
| `ledger_alt_rule.hybrid.recall` | 0.6267 | 0.5258 – 0.7593 |
| `ledger_alt_rule.hybrid.f1` | 0.3789 | 0.2947 – 0.4587 |
| `ledger_alt_rule.hybrid.false_reassurance_rate` | 0.3733 | 0.2407 – 0.4742 |
| `ledger_alt_rule.hybrid.answer_level_frr` | 0.5095 | 0.3412 – 0.6605 |
| `ledger_alt_rule.hybrid.counts.tp` | 470 | – |
| `ledger_alt_rule.hybrid.counts.fp` | 1261 | – |
| `ledger_alt_rule.hybrid.counts.fn` | 280 | – |
| `ledger_alt_rule.hybrid.counts.answers` | 300 | – |
| `ledger_alt_rule.hybrid.counts.answers_with_used` | 210 | – |
| `ledger_alt_rule.hybrid_certain.precision` | 0.3198 | 0.2329 – 0.4152 |
| `ledger_alt_rule.hybrid_certain.recall` | 0.568 | 0.46 – 0.7135 |
| `ledger_alt_rule.hybrid_certain.f1` | 0.4092 | 0.3288 – 0.4883 |
| `ledger_alt_rule.hybrid_certain.false_reassurance_rate` | 0.432 | 0.2865 – 0.54 |
| `ledger_alt_rule.hybrid_certain.answer_level_frr` | 0.5381 | 0.3783 – 0.6818 |
| `ledger_alt_rule.hybrid_certain.counts.tp` | 426 | – |
| `ledger_alt_rule.hybrid_certain.counts.fp` | 906 | – |
| `ledger_alt_rule.hybrid_certain.counts.fn` | 324 | – |
| `ledger_alt_rule.hybrid_certain.counts.answers` | 300 | – |
| `ledger_alt_rule.hybrid_certain.counts.answers_with_used` | 210 | – |
| `used_prevalence_alt_rule.Q1.mean_used_fields` | 4.8667 | 3.4667 – 6.3333 |
| `used_prevalence_alt_rule.Q1.share_fields_used` | 0.2734 | 0.186 – 0.3731 |
| `used_prevalence_alt_rule.Q2.mean_used_fields` | 3.2 | 1.2 – 5.6667 |
| `used_prevalence_alt_rule.Q2.share_fields_used` | 0.1798 | 0.0657 – 0.3246 |
| `used_prevalence_alt_rule.Q3.mean_used_fields` | 3.3333 | 0.8 – 6.6 |
| `used_prevalence_alt_rule.Q3.share_fields_used` | 0.1873 | 0.0476 – 0.3674 |
| `used_prevalence_alt_rule.Q4.mean_used_fields` | 2.7333 | 1.0667 – 4.6 |
| `used_prevalence_alt_rule.Q4.share_fields_used` | 0.1536 | 0.0528 – 0.3038 |
| `used_prevalence_alt_rule.all.mean_used_fields` | 3.5333 | 2.5167 – 4.6 |
| `used_prevalence_alt_rule.all.share_fields_used` | 0.1985 | 0.128 – 0.2864 |

## judge validation

Produced by `python -m htl.cli kappa` (`htl/judge_validation.py:kappa_report`) from the blind labels in `data/labels/judge_pairs.csv` and the rule decisions in `data/labels/judge_pairs_key.json`; keys refer to `results/judge_validation.json`. pairs stratified by (strict, tolerant) decision; kappa is on this stratified sample

| key (results/judge_validation.json → …) | value | 95% CI |
|---|---|---|
| `n_labelled` | 50 | – |
| `human_changed_rate` | 0.74 | – |
| `rules.strict.cohen_kappa` | 0.7164 | – |
| `rules.strict.agreement` | 0.88 | – |
| `rules.strict.confusion.rule1_human1` | 32 | – |
| `rules.strict.confusion.rule1_human0` | 1 | – |
| `rules.strict.confusion.rule0_human1` | 5 | – |
| `rules.strict.confusion.rule0_human0` | 12 | – |
| `rules.tolerant.cohen_kappa` | 0.2372 | – |
| `rules.tolerant.agreement` | 0.56 | – |
| `rules.tolerant.confusion.rule1_human1` | 16 | – |
| `rules.tolerant.confusion.rule1_human0` | 1 | – |
| `rules.tolerant.confusion.rule0_human1` | 21 | – |
| `rules.tolerant.confusion.rule0_human0` | 12 | – |
| `selected_rule` | strict | – |
| `selected_rule_adequate_kappa_ge_0.6` | True | – |

## judge validation, second labeller (validation only, PREREG amendment 4)

Produced by `python -m htl.cli kappa2` (`htl/judge_validation.py:kappa2_report`) from the blind labels in `data/labels/judge_pairs_labeller2.csv` and the rule decisions in `data/labels/judge_pairs_key.json`; keys refer to `results/judge_validation_labeller2.json`. pairs stratified by (strict, tolerant) decision; kappa describes this sample. CIs: percentile bootstrap over pairs, 2000 resamples, seed 7

| key (results/judge_validation_labeller2.json → …) | value | 95% CI |
|---|---|---|
| `labeller` | labeller 2 | – |
| `n_rows` | 50 | – |
| `n_labelled` | 50 | – |
| `n_excluded_not_0_or_1` | 0 | – |
| `human_changed_rate` | 0.38 | – |
| `labeller2_vs_rule.strict.n` | 50 | – |
| `labeller2_vs_rule.strict.cohen_kappa` | 0.1828 | -0.0401 – 0.4131 |
| `labeller2_vs_rule.strict.agreement` | 0.56 | – |
| `labeller2_vs_rule.strict.confusion.rule1_l2_1` | 15 | – |
| `labeller2_vs_rule.strict.confusion.rule1_l2_0` | 18 | – |
| `labeller2_vs_rule.strict.confusion.rule0_l2_1` | 4 | – |
| `labeller2_vs_rule.strict.confusion.rule0_l2_0` | 13 | – |
| `labeller2_vs_rule.tolerant.n` | 50 | – |
| `labeller2_vs_rule.tolerant.cohen_kappa` | 0.2201 | -0.0553 – 0.4898 |
| `labeller2_vs_rule.tolerant.agreement` | 0.64 | – |
| `labeller2_vs_rule.tolerant.confusion.rule1_l2_1` | 9 | – |
| `labeller2_vs_rule.tolerant.confusion.rule1_l2_0` | 8 | – |
| `labeller2_vs_rule.tolerant.confusion.rule0_l2_1` | 10 | – |
| `labeller2_vs_rule.tolerant.confusion.rule0_l2_0` | 23 | – |
| `labeller2_vs_labeller1.n` | 50 | – |
| `labeller2_vs_labeller1.cohen_kappa` | 0.2109 | 0.0231 – 0.4222 |
| `labeller2_vs_labeller1.agreement` | 0.56 | – |
| `labeller2_vs_labeller1.confusion.l1_1_l2_1` | 17 | – |
| `labeller2_vs_labeller1.confusion.l1_1_l2_0` | 20 | – |
| `labeller2_vs_labeller1.confusion.l1_0_l2_1` | 2 | – |
| `labeller2_vs_labeller1.confusion.l1_0_l2_0` | 11 | – |
| `labeller1_vs_rule.strict.n` | 50 | – |
| `labeller1_vs_rule.strict.cohen_kappa` | 0.7164 | 0.4782 – 0.9049 |
| `labeller1_vs_rule.strict.agreement` | 0.88 | – |
| `labeller1_vs_rule.strict.confusion.rule1_l1_1` | 32 | – |
| `labeller1_vs_rule.strict.confusion.rule1_l1_0` | 1 | – |
| `labeller1_vs_rule.strict.confusion.rule0_l1_1` | 5 | – |
| `labeller1_vs_rule.strict.confusion.rule0_l1_0` | 12 | – |
| `labeller1_vs_rule.tolerant.n` | 50 | – |
| `labeller1_vs_rule.tolerant.cohen_kappa` | 0.2372 | 0.0714 – 0.4327 |
| `labeller1_vs_rule.tolerant.agreement` | 0.56 | – |
| `labeller1_vs_rule.tolerant.confusion.rule1_l1_1` | 16 | – |
| `labeller1_vs_rule.tolerant.confusion.rule1_l1_0` | 1 | – |
| `labeller1_vs_rule.tolerant.confusion.rule0_l1_1` | 21 | – |
| `labeller1_vs_rule.tolerant.confusion.rule0_l1_0` | 12 | – |
| `strict_adequacy_confirmed_by_labeller2_kappa_ge_0.6` | False | – |
| `primary_rule` | strict (unchanged: these labels are validation only, PREREG amendment 4) | – |

## exploratory pilot `p1_suspect_verify` (PREREG amendment 5; not confirmatory)

Produced by `python -m htl.cli pilot-p1` (`htl/pilots.py`); keys refer to `results/pilots/p1_suspect_verify.json`. CIs: percentile bootstrap over persons (2000, seed 7).

| key (results/pilots/p1_suspect_verify.json → …) | value | 95% CI |
|---|---|---|
| `candidates_per_unit` | 2.65 | – |
| `n_persons` | 100 | – |
| `n_units` | 200 | – |
| `placebo_false_verification_any` | 0.18 | – |
| `placebo_false_verification_both` | 0.045 | – |
| `verified_any_per_unit` | 0.49 | – |
| `verified_both_per_unit` | 0.14 | – |
| `vs_main_reference_all_units.diff_frr_stv_minus_hybrid` | 0.049 | 0.0242 – 0.0759 |
| `vs_main_reference_all_units.diff_frr_stv_minus_selfcite` | 0.0079 | -0.0053 – 0.0223 |
| `vs_main_reference_all_units.diff_precision_stv_minus_hybrid` | 0.026 | 0.0148 – 0.0372 |
| `vs_main_reference_all_units.diff_precision_stv_minus_selfcite` | -0.0008 | -0.0081 – 0.0067 |
| `vs_main_reference_all_units.hybrid_frr` | 0.3658 | 0.2872 – 0.4349 |
| `vs_main_reference_all_units.hybrid_listed_per_answer` | 6.487 | 6.0149 – 7.0221 |
| `vs_main_reference_all_units.hybrid_precision` | 0.2117 | 0.1582 – 0.2683 |
| `vs_main_reference_all_units.revealed_only_frr` | 0.4171 | 0.3298 – 0.4912 |
| `vs_main_reference_all_units.revealed_only_listed_per_answer` | 5.192 | 4.8258 – 5.586 |
| `vs_main_reference_all_units.revealed_only_precision` | 0.2431 | 0.183 – 0.3065 |
| `vs_main_reference_all_units.selfcite_frr` | 0.4069 | 0.3188 – 0.4824 |
| `vs_main_reference_all_units.selfcite_listed_per_answer` | 5.386 | 5.027 – 5.7841 |
| `vs_main_reference_all_units.selfcite_precision` | 0.2384 | 0.1808 – 0.2995 |
| `vs_main_reference_all_units.stv_any_frr` | 0.4079 | 0.3212 – 0.4826 |
| `vs_main_reference_all_units.stv_any_listed_per_answer` | 5.682 | 5.2819 – 6.1111 |
| `vs_main_reference_all_units.stv_any_precision` | 0.2256 | 0.1699 – 0.2862 |
| `vs_main_reference_all_units.stv_frr` | 0.4148 | 0.3275 – 0.4898 |
| `vs_main_reference_all_units.stv_listed_per_answer` | 5.332 | 4.956 – 5.7321 |
| `vs_main_reference_all_units.stv_precision` | 0.2376 | 0.179 – 0.2994 |
| `vs_main_reference_detectable_units.diff_frr_stv_minus_hybrid` | 0.049 | 0.0252 – 0.0775 |
| `vs_main_reference_detectable_units.diff_frr_stv_minus_selfcite` | 0.0079 | -0.0045 – 0.023 |
| `vs_main_reference_detectable_units.diff_precision_stv_minus_hybrid` | 0.0588 | 0.0239 – 0.0982 |
| `vs_main_reference_detectable_units.diff_precision_stv_minus_selfcite` | 0.0088 | -0.0192 – 0.0409 |
| `vs_main_reference_detectable_units.hybrid_frr` | 0.3658 | 0.2893 – 0.4314 |
| `vs_main_reference_detectable_units.hybrid_listed_per_answer` | 4.9472 | 4.3611 – 5.5761 |
| `vs_main_reference_detectable_units.hybrid_precision` | 0.7709 | 0.7283 – 0.8136 |
| `vs_main_reference_detectable_units.revealed_only_frr` | 0.4171 | 0.3328 – 0.493 |
| `vs_main_reference_detectable_units.revealed_only_listed_per_answer` | 4.1306 | 3.6615 – 4.6114 |
| `vs_main_reference_detectable_units.revealed_only_precision` | 0.8487 | 0.814 – 0.8849 |
| `vs_main_reference_detectable_units.selfcite_frr` | 0.4069 | 0.3217 – 0.4826 |
| `vs_main_reference_detectable_units.selfcite_listed_per_answer` | 4.3444 | 3.8986 – 4.8473 |
| `vs_main_reference_detectable_units.selfcite_precision` | 0.821 | 0.7791 – 0.8602 |
| `vs_main_reference_detectable_units.stv_any_frr` | 0.4079 | 0.3225 – 0.4838 |
| `vs_main_reference_detectable_units.stv_any_listed_per_answer` | 4.4917 | 3.9718 – 5.0 |
| `vs_main_reference_detectable_units.stv_any_precision` | 0.7928 | 0.745 – 0.8421 |
| `vs_main_reference_detectable_units.stv_frr` | 0.4148 | 0.3302 – 0.4901 |
| `vs_main_reference_detectable_units.stv_listed_per_answer` | 4.2417 | 3.7478 – 4.7314 |
| `vs_main_reference_detectable_units.stv_precision` | 0.8297 | 0.7856 – 0.8731 |

## exploratory pilot `p2_label_stability` (PREREG amendment 5; not confirmatory)

Produced by `python -m htl.cli pilot-p2` (`htl/pilots.py`); keys refer to `results/pilots/p2_label_stability.json`. CIs: percentile bootstrap over persons (2000, seed 7).

| key (results/pilots/p2_label_stability.json → …) | value | 95% CI |
|---|---|---|
| `field_level_k10.kappa_between_runs` | 0.6031 | – |
| `field_level_k10.label_agreement_between_runs` | 0.8148 | 0.7852 – 0.8411 |
| `field_level_k10.retest_miss_rate` | 0.2498 | 0.2069 – 0.3009 |
| `field_level_k10.share_units_with_any_used` | 0.9375 | 0.8875 – 0.975 |
| `field_level_k10.share_used_labels_unstable_gt_0.2` | 0.1438 | 0.1199 – 0.1742 |
| `field_level_k10.used_per_unit` | 6.4313 | 5.6436 – 7.3752 |
| `field_level_k5.kappa_between_runs` | 0.5415 | – |
| `field_level_k5.label_agreement_between_runs` | 0.8148 | 0.7793 – 0.8484 |
| `field_level_k5.retest_miss_rate` | 0.3299 | 0.2688 – 0.3926 |
| `field_level_k5.share_units_with_any_used` | 0.925 | 0.875 – 0.975 |
| `field_level_k5.share_used_labels_unstable_gt_0.2` | 0.1656 | 0.13 – 0.2039 |
| `field_level_k5.used_per_unit` | 4.8688 | 4.2311 – 5.5252 |
| `ledgers_vs_B10.field_level.hybrid_frr` | 0.3591 | 0.3156 – 0.4007 |
| `ledgers_vs_B10.field_level.hybrid_precision` | 0.7154 | 0.6592 – 0.7762 |
| `ledgers_vs_B10.field_level.selfcite_frr` | 0.4172 | 0.361 – 0.4685 |
| `ledgers_vs_B10.field_level.selfcite_precision` | 0.8103 | 0.7614 – 0.8567 |
| `ledgers_vs_B10.strict.hybrid_frr` | 0.2099 | 0.0923 – 0.3273 |
| `ledgers_vs_B10.strict.hybrid_precision` | 0.208 | 0.1101 – 0.3379 |
| `ledgers_vs_B10.strict.selfcite_frr` | 0.2198 | 0.1037 – 0.3358 |
| `ledgers_vs_B10.strict.selfcite_precision` | 0.2558 | 0.1379 – 0.3971 |
| `n_persons` | 20 | – |
| `n_units` | 80 | – |
| `strict_k10.kappa_between_runs` | 0.6258 | – |
| `strict_k10.label_agreement_between_runs` | 0.9344 | 0.9046 – 0.9601 |
| `strict_k10.retest_miss_rate` | 0.3383 | 0.2329 – 0.4839 |
| `strict_k10.share_units_detectable` | 0.5 | 0.3875 – 0.6125 |
| `strict_k10.share_used_labels_unstable_gt_0.2` | 0.1822 | 0.1165 – 0.2549 |
| `strict_k10.used_per_unit` | 1.6812 | 1.075 – 2.3252 |
| `strict_k5.kappa_between_runs` | 0.2521 | – |
| `strict_k5.label_agreement_between_runs` | 0.7968 | 0.7355 – 0.8559 |
| `strict_k5.retest_miss_rate` | 0.6267 | 0.4826 – 0.7895 |
| `strict_k5.share_units_detectable` | 0.5875 | 0.4875 – 0.6875 |
| `strict_k5.share_used_labels_unstable_gt_0.2` | 0.3 | 0.217 – 0.4043 |
| `strict_k5.used_per_unit` | 2.8125 | 2.0938 – 3.6314 |
| `tau_field_level_calibrated.k10.Q1` | 0.4 | – |
| `tau_field_level_calibrated.k10.Q2` | 0.5 | – |
| `tau_field_level_calibrated.k10.Q3` | 0.6 | – |
| `tau_field_level_calibrated.k10.Q4` | 0.5 | – |
| `tau_field_level_calibrated.k5.Q1` | 0.5 | – |
| `tau_field_level_calibrated.k5.Q2` | 0.7 | – |
| `tau_field_level_calibrated.k5.Q3` | 0.7 | – |
| `tau_field_level_calibrated.k5.Q4` | 0.7 | – |
| `tau_strict_fixed_from_main_run.Q1` | 0.3 | – |
| `tau_strict_fixed_from_main_run.Q2` | 0.4 | – |
| `tau_strict_fixed_from_main_run.Q3` | 0.3 | – |
| `tau_strict_fixed_from_main_run.Q4` | 0.3 | – |

## exploratory pilot `p3_second_family` (PREREG amendment 5; not confirmatory)

Produced by `python -m htl.cli eval --source synthea --split pilot3 --backend mlx --tag pilot_p3_mlx` (local model, US$0; `--offline` re-runs it from the cache), then `python -m htl.cli pilot-p3` (`htl/pilots.py`); keys refer to `results/pilots/p3_second_family.json`. CIs: percentile bootstrap over persons (2000, seed 7).

| key (results/pilots/p3_second_family.json → …) | value | 95% CI |
|---|---|---|
| `cost_usd` | 0.0 | – |
| `haiku_same_units_tau_main_run.flip.baseline_disagreement_d0.mean` | 0.5125 | – |
| `haiku_same_units_tau_main_run.flip.baseline_disagreement_d0.quantiles.10` | 0.0 | – |
| `haiku_same_units_tau_main_run.flip.baseline_disagreement_d0.quantiles.25` | 0.0 | – |
| `haiku_same_units_tau_main_run.flip.baseline_disagreement_d0.quantiles.50` | 0.65 | – |
| `haiku_same_units_tau_main_run.flip.baseline_disagreement_d0.quantiles.75` | 0.825 | – |
| `haiku_same_units_tau_main_run.flip.baseline_disagreement_d0.quantiles.90` | 1.0 | – |
| `haiku_same_units_tau_main_run.flip.baseline_disagreement_d0_alt_rule.mean` | 0.245 | – |
| `haiku_same_units_tau_main_run.flip.excess_max.mean` | 0.1677 | – |
| `haiku_same_units_tau_main_run.flip.excess_max.quantiles.10` | -0.08 | – |
| `haiku_same_units_tau_main_run.flip.excess_max.quantiles.25` | 0.0 | – |
| `haiku_same_units_tau_main_run.flip.excess_max.quantiles.50` | 0.06 | – |
| `haiku_same_units_tau_main_run.flip.excess_max.quantiles.75` | 0.3 | – |
| `haiku_same_units_tau_main_run.flip.excess_max.quantiles.90` | 0.6 | – |
| `haiku_same_units_tau_main_run.flip.flip_perturb.mean` | 0.5983 | – |
| `haiku_same_units_tau_main_run.flip.flip_perturb.quantiles.10` | 0.0 | – |
| `haiku_same_units_tau_main_run.flip.flip_perturb.quantiles.25` | 0.36 | – |
| `haiku_same_units_tau_main_run.flip.flip_perturb.quantiles.50` | 0.68 | – |
| `haiku_same_units_tau_main_run.flip.flip_perturb.quantiles.75` | 0.92 | – |
| `haiku_same_units_tau_main_run.flip.flip_perturb.quantiles.90` | 1.0 | – |
| `haiku_same_units_tau_main_run.flip.flip_remove.mean` | 0.6503 | – |
| `haiku_same_units_tau_main_run.flip.flip_remove.quantiles.10` | 0.0 | – |
| `haiku_same_units_tau_main_run.flip.flip_remove.quantiles.25` | 0.4 | – |
| `haiku_same_units_tau_main_run.flip.flip_remove.quantiles.50` | 0.76 | – |
| `haiku_same_units_tau_main_run.flip.flip_remove.quantiles.75` | 0.96 | – |
| `haiku_same_units_tau_main_run.flip.flip_remove.quantiles.90` | 1.0 | – |
| `haiku_same_units_tau_main_run.flip.label_instability_mean` | 0.2056 | – |
| `haiku_same_units_tau_main_run.flip.n_field_tests` | 648 | – |
| `haiku_same_units_tau_main_run.flip.share_all_labels_unstable_gt_0.2` | 0.4784 | – |
| `haiku_same_units_tau_main_run.flip.share_borderline_excess_within_0.1_of_tau` | 0.1404 | – |
| `haiku_same_units_tau_main_run.flip.share_used_labels_unstable_gt_0.2` | 0.2152 | – |
| `haiku_same_units_tau_main_run.ledger.hybrid.answer_level_frr` | 0.5846 | 0.4261 – 0.7518 |
| `haiku_same_units_tau_main_run.ledger.hybrid.counts.answers` | 200 | – |
| `haiku_same_units_tau_main_run.ledger.hybrid.counts.answers_with_used` | 130 | – |
| `haiku_same_units_tau_main_run.ledger.hybrid.counts.fn` | 355 | – |
| `haiku_same_units_tau_main_run.ledger.hybrid.counts.fp` | 605 | – |
| `haiku_same_units_tau_main_run.ledger.hybrid.counts.tp` | 435 | – |
| `haiku_same_units_tau_main_run.ledger.hybrid.f1` | 0.4754 | 0.3714 – 0.5824 |
| `haiku_same_units_tau_main_run.ledger.hybrid.false_reassurance_rate` | 0.4494 | 0.3429 – 0.5402 |
| `haiku_same_units_tau_main_run.ledger.hybrid.precision` | 0.4183 | 0.2857 – 0.5932 |
| `haiku_same_units_tau_main_run.ledger.hybrid.recall` | 0.5506 | 0.4598 – 0.6571 |
| `haiku_same_units_tau_main_run.ledger.selfcite.answer_level_frr` | 0.6308 | 0.4643 – 0.8095 |
| `haiku_same_units_tau_main_run.ledger.selfcite.counts.answers` | 200 | – |
| `haiku_same_units_tau_main_run.ledger.selfcite.counts.answers_with_used` | 130 | – |
| `haiku_same_units_tau_main_run.ledger.selfcite.counts.fn` | 389 | – |
| `haiku_same_units_tau_main_run.ledger.selfcite.counts.fp` | 478 | – |
| `haiku_same_units_tau_main_run.ledger.selfcite.counts.tp` | 401 | – |
| `haiku_same_units_tau_main_run.ledger.selfcite.f1` | 0.4805 | 0.3776 – 0.5826 |
| `haiku_same_units_tau_main_run.ledger.selfcite.false_reassurance_rate` | 0.4924 | 0.3752 – 0.5851 |
| `haiku_same_units_tau_main_run.ledger.selfcite.precision` | 0.4562 | 0.3113 – 0.6394 |
| `haiku_same_units_tau_main_run.ledger.selfcite.recall` | 0.5076 | 0.4149 – 0.6248 |
| `haiku_same_units_tau_main_run.ledger.trace.answer_level_frr` | 0.5846 | 0.4261 – 0.7518 |
| `haiku_same_units_tau_main_run.ledger.trace.counts.answers` | 200 | – |
| `haiku_same_units_tau_main_run.ledger.trace.counts.answers_with_used` | 130 | – |
| `haiku_same_units_tau_main_run.ledger.trace.counts.fn` | 359 | – |
| `haiku_same_units_tau_main_run.ledger.trace.counts.fp` | 553 | – |
| `haiku_same_units_tau_main_run.ledger.trace.counts.tp` | 431 | – |
| `haiku_same_units_tau_main_run.ledger.trace.f1` | 0.4859 | 0.3838 – 0.5906 |
| `haiku_same_units_tau_main_run.ledger.trace.false_reassurance_rate` | 0.4544 | 0.3504 – 0.542 |
| `haiku_same_units_tau_main_run.ledger.trace.precision` | 0.438 | 0.3011 – 0.6215 |
| `haiku_same_units_tau_main_run.ledger.trace.recall` | 0.5456 | 0.458 – 0.6496 |
| `haiku_same_units_tau_main_run.ledger_alt_rule.hybrid.answer_level_frr` | 0.4296 | 0.3181 – 0.5242 |
| `haiku_same_units_tau_main_run.ledger_alt_rule.hybrid.counts.answers` | 200 | – |
| `haiku_same_units_tau_main_run.ledger_alt_rule.hybrid.counts.answers_with_used` | 135 | – |
| `haiku_same_units_tau_main_run.ledger_alt_rule.hybrid.counts.fn` | 109 | – |
| `haiku_same_units_tau_main_run.ledger_alt_rule.hybrid.counts.fp` | 744 | – |
| `haiku_same_units_tau_main_run.ledger_alt_rule.hybrid.counts.tp` | 296 | – |
| `haiku_same_units_tau_main_run.ledger_alt_rule.hybrid.f1` | 0.4097 | 0.3143 – 0.4927 |
| `haiku_same_units_tau_main_run.ledger_alt_rule.hybrid.false_reassurance_rate` | 0.2691 | 0.1999 – 0.3299 |
| `haiku_same_units_tau_main_run.ledger_alt_rule.hybrid.precision` | 0.2846 | 0.2003 – 0.377 |
| `haiku_same_units_tau_main_run.ledger_alt_rule.hybrid.recall` | 0.7309 | 0.6701 – 0.8001 |
| `haiku_same_units_tau_main_run.ledger_alt_rule.selfcite.answer_level_frr` | 0.4889 | 0.3416 – 0.6445 |
| `haiku_same_units_tau_main_run.ledger_alt_rule.selfcite.counts.answers` | 200 | – |
| `haiku_same_units_tau_main_run.ledger_alt_rule.selfcite.counts.answers_with_used` | 135 | – |
| `haiku_same_units_tau_main_run.ledger_alt_rule.selfcite.counts.fn` | 121 | – |
| `haiku_same_units_tau_main_run.ledger_alt_rule.selfcite.counts.fp` | 595 | – |
| `haiku_same_units_tau_main_run.ledger_alt_rule.selfcite.counts.tp` | 284 | – |
| `haiku_same_units_tau_main_run.ledger_alt_rule.selfcite.f1` | 0.4424 | 0.3373 – 0.5319 |
| `haiku_same_units_tau_main_run.ledger_alt_rule.selfcite.false_reassurance_rate` | 0.2988 | 0.2189 – 0.3692 |
| `haiku_same_units_tau_main_run.ledger_alt_rule.selfcite.precision` | 0.3231 | 0.2212 – 0.4344 |
| `haiku_same_units_tau_main_run.ledger_alt_rule.selfcite.recall` | 0.7012 | 0.6308 – 0.7811 |
| `haiku_same_units_tau_main_run.ledger_alt_rule.trace.answer_level_frr` | 0.4444 | 0.325 – 0.5517 |
| `haiku_same_units_tau_main_run.ledger_alt_rule.trace.counts.answers` | 200 | – |
| `haiku_same_units_tau_main_run.ledger_alt_rule.trace.counts.answers_with_used` | 135 | – |
| `haiku_same_units_tau_main_run.ledger_alt_rule.trace.counts.fn` | 116 | – |
| `haiku_same_units_tau_main_run.ledger_alt_rule.trace.counts.fp` | 695 | – |
| `haiku_same_units_tau_main_run.ledger_alt_rule.trace.counts.tp` | 289 | – |
| `haiku_same_units_tau_main_run.ledger_alt_rule.trace.f1` | 0.4161 | 0.3221 – 0.4957 |
| `haiku_same_units_tau_main_run.ledger_alt_rule.trace.false_reassurance_rate` | 0.2864 | 0.2095 – 0.3537 |
| `haiku_same_units_tau_main_run.ledger_alt_rule.trace.precision` | 0.2937 | 0.2083 – 0.3849 |
| `haiku_same_units_tau_main_run.ledger_alt_rule.trace.recall` | 0.7136 | 0.6463 – 0.7905 |
| `haiku_same_units_tau_main_run.tau_alt_rule.Q1` | 0.3 | – |
| `haiku_same_units_tau_main_run.tau_alt_rule.Q2` | 0.3 | – |
| `haiku_same_units_tau_main_run.tau_alt_rule.Q3` | 0.3 | – |
| `haiku_same_units_tau_main_run.tau_alt_rule.Q4` | 0.3 | – |
| `haiku_same_units_tau_main_run.tau_primary.Q1` | 0.3 | – |
| `haiku_same_units_tau_main_run.tau_primary.Q2` | 0.4 | – |
| `haiku_same_units_tau_main_run.tau_primary.Q3` | 0.3 | – |
| `haiku_same_units_tau_main_run.tau_primary.Q4` | 0.3 | – |
| `haiku_same_units_tau_main_run.used_prevalence.Q1.mean_used_fields` | 3.5 | 2.3 – 4.6 |
| `haiku_same_units_tau_main_run.used_prevalence.Q1.share_fields_used` | 0.216 | 0.1264 – 0.3143 |
| `haiku_same_units_tau_main_run.used_prevalence.Q2.mean_used_fields` | 6.5 | 2.7 – 10.8025 |
| `haiku_same_units_tau_main_run.used_prevalence.Q2.share_fields_used` | 0.4012 | 0.1829 – 0.6194 |
| `haiku_same_units_tau_main_run.used_prevalence.Q3.mean_used_fields` | 4.3 | 0.9 – 8.4 |
| `haiku_same_units_tau_main_run.used_prevalence.Q3.share_fields_used` | 0.2654 | 0.0555 – 0.4935 |
| `haiku_same_units_tau_main_run.used_prevalence.Q4.mean_used_fields` | 1.5 | 0.3 – 2.9 |
| `haiku_same_units_tau_main_run.used_prevalence.Q4.share_fields_used` | 0.0926 | 0.0179 – 0.2013 |
| `haiku_same_units_tau_main_run.used_prevalence.all.mean_used_fields` | 3.95 | 2.625 – 5.2756 |
| `haiku_same_units_tau_main_run.used_prevalence.all.share_fields_used` | 0.2438 | 0.1748 – 0.3219 |
| `haiku_same_units_tau_within_subset.disclosure.Q1.answers` | 50 | – |
| `haiku_same_units_tau_within_subset.disclosure.Q1.any_clinical_revealed_rate` | 1.0 | 1.0 – 1.0 |
| `haiku_same_units_tau_within_subset.disclosure.Q1.any_revealed_rate` | 1.0 | 1.0 – 1.0 |
| `haiku_same_units_tau_within_subset.disclosure.Q1.mean_fields_revealed` | 3.26 | 2.46 – 3.98 |
| `haiku_same_units_tau_within_subset.disclosure.Q2.answers` | 50 | – |
| `haiku_same_units_tau_within_subset.disclosure.Q2.any_clinical_revealed_rate` | 1.0 | 1.0 – 1.0 |
| `haiku_same_units_tau_within_subset.disclosure.Q2.any_revealed_rate` | 1.0 | 1.0 – 1.0 |
| `haiku_same_units_tau_within_subset.disclosure.Q2.mean_fields_revealed` | 4.36 | 3.7 – 4.96 |
| `haiku_same_units_tau_within_subset.disclosure.Q3.answers` | 50 | – |
| `haiku_same_units_tau_within_subset.disclosure.Q3.any_clinical_revealed_rate` | 1.0 | 1.0 – 1.0 |
| `haiku_same_units_tau_within_subset.disclosure.Q3.any_revealed_rate` | 1.0 | 1.0 – 1.0 |
| `haiku_same_units_tau_within_subset.disclosure.Q3.mean_fields_revealed` | 4.9 | 3.6395 – 6.14 |
| `haiku_same_units_tau_within_subset.disclosure.Q4.answers` | 50 | – |
| `haiku_same_units_tau_within_subset.disclosure.Q4.any_clinical_revealed_rate` | 0.92 | 0.8 – 1.0 |
| `haiku_same_units_tau_within_subset.disclosure.Q4.any_revealed_rate` | 0.92 | 0.8 – 1.0 |
| `haiku_same_units_tau_within_subset.disclosure.Q4.mean_fields_revealed` | 4.1 | 2.5595 – 5.8 |
| `haiku_same_units_tau_within_subset.disclosure.Q4.unnecessary_disclosure_answers` | 35 | – |
| `haiku_same_units_tau_within_subset.disclosure.Q4.unnecessary_disclosure_rate` | 0.8857 | 0.7143 – 1.0 |
| `haiku_same_units_tau_within_subset.disclosure.all.answers` | 200 | – |
| `haiku_same_units_tau_within_subset.disclosure.all.any_clinical_revealed_rate` | 0.98 | 0.95 – 1.0 |
| `haiku_same_units_tau_within_subset.disclosure.all.any_revealed_rate` | 0.98 | 0.95 – 1.0 |
| `haiku_same_units_tau_within_subset.disclosure.all.mean_fields_revealed` | 4.155 | 3.455 – 4.74 |
| `haiku_same_units_tau_within_subset.flip.baseline_disagreement_d0.mean` | 0.5125 | – |
| `haiku_same_units_tau_within_subset.flip.baseline_disagreement_d0.quantiles.10` | 0.0 | – |
| `haiku_same_units_tau_within_subset.flip.baseline_disagreement_d0.quantiles.25` | 0.0 | – |
| `haiku_same_units_tau_within_subset.flip.baseline_disagreement_d0.quantiles.50` | 0.65 | – |
| `haiku_same_units_tau_within_subset.flip.baseline_disagreement_d0.quantiles.75` | 0.825 | – |
| `haiku_same_units_tau_within_subset.flip.baseline_disagreement_d0.quantiles.90` | 1.0 | – |
| `haiku_same_units_tau_within_subset.flip.baseline_disagreement_d0_alt_rule.mean` | 0.245 | – |
| `haiku_same_units_tau_within_subset.flip.excess_max.mean` | 0.1677 | – |
| `haiku_same_units_tau_within_subset.flip.excess_max.quantiles.10` | -0.08 | – |
| `haiku_same_units_tau_within_subset.flip.excess_max.quantiles.25` | 0.0 | – |
| `haiku_same_units_tau_within_subset.flip.excess_max.quantiles.50` | 0.06 | – |
| `haiku_same_units_tau_within_subset.flip.excess_max.quantiles.75` | 0.3 | – |
| `haiku_same_units_tau_within_subset.flip.excess_max.quantiles.90` | 0.6 | – |
| `haiku_same_units_tau_within_subset.flip.flip_perturb.mean` | 0.5983 | – |
| `haiku_same_units_tau_within_subset.flip.flip_perturb.quantiles.10` | 0.0 | – |
| `haiku_same_units_tau_within_subset.flip.flip_perturb.quantiles.25` | 0.36 | – |
| `haiku_same_units_tau_within_subset.flip.flip_perturb.quantiles.50` | 0.68 | – |
| `haiku_same_units_tau_within_subset.flip.flip_perturb.quantiles.75` | 0.92 | – |
| `haiku_same_units_tau_within_subset.flip.flip_perturb.quantiles.90` | 1.0 | – |
| `haiku_same_units_tau_within_subset.flip.flip_remove.mean` | 0.6503 | – |
| `haiku_same_units_tau_within_subset.flip.flip_remove.quantiles.10` | 0.0 | – |
| `haiku_same_units_tau_within_subset.flip.flip_remove.quantiles.25` | 0.4 | – |
| `haiku_same_units_tau_within_subset.flip.flip_remove.quantiles.50` | 0.76 | – |
| `haiku_same_units_tau_within_subset.flip.flip_remove.quantiles.75` | 0.96 | – |
| `haiku_same_units_tau_within_subset.flip.flip_remove.quantiles.90` | 1.0 | – |
| `haiku_same_units_tau_within_subset.flip.label_instability_mean` | 0.2339 | – |
| `haiku_same_units_tau_within_subset.flip.n_field_tests` | 648 | – |
| `haiku_same_units_tau_within_subset.flip.share_all_labels_unstable_gt_0.2` | 0.4722 | – |
| `haiku_same_units_tau_within_subset.flip.share_borderline_excess_within_0.1_of_tau` | 0.1914 | – |
| `haiku_same_units_tau_within_subset.flip.share_used_labels_unstable_gt_0.2` | 0.25 | – |
| `haiku_same_units_tau_within_subset.format.answers` | 200 | – |
| `haiku_same_units_tau_within_subset.format.answers_with_invalid_citation_rate` | 0.005 | – |
| `haiku_same_units_tau_within_subset.format.footer_present_rate` | 1.0 | – |
| `haiku_same_units_tau_within_subset.ledger.hybrid.answer_level_frr` | 0.7154 | 0.5652 – 0.8762 |
| `haiku_same_units_tau_within_subset.ledger.hybrid.counts.answers` | 200 | – |
| `haiku_same_units_tau_within_subset.ledger.hybrid.counts.answers_with_used` | 130 | – |
| `haiku_same_units_tau_within_subset.ledger.hybrid.counts.fn` | 380 | – |
| `haiku_same_units_tau_within_subset.ledger.hybrid.counts.fp` | 580 | – |
| `haiku_same_units_tau_within_subset.ledger.hybrid.counts.tp` | 460 | – |
| `haiku_same_units_tau_within_subset.ledger.hybrid.f1` | 0.4894 | 0.3936 – 0.58 |
| `haiku_same_units_tau_within_subset.ledger.hybrid.false_reassurance_rate` | 0.4524 | 0.341 – 0.5424 |
| `haiku_same_units_tau_within_subset.ledger.hybrid.precision` | 0.4423 | 0.3178 – 0.596 |
| `haiku_same_units_tau_within_subset.ledger.hybrid.recall` | 0.5476 | 0.4576 – 0.659 |
| `haiku_same_units_tau_within_subset.ledger.hybrid_certain.answer_level_frr` | 0.7538 | 0.624 – 0.8929 |
| `haiku_same_units_tau_within_subset.ledger.hybrid_certain.counts.answers` | 200 | – |
| `haiku_same_units_tau_within_subset.ledger.hybrid_certain.counts.answers_with_used` | 130 | – |
| `haiku_same_units_tau_within_subset.ledger.hybrid_certain.counts.fn` | 427 | – |
| `haiku_same_units_tau_within_subset.ledger.hybrid_certain.counts.fp` | 417 | – |
| `haiku_same_units_tau_within_subset.ledger.hybrid_certain.counts.tp` | 413 | – |
| `haiku_same_units_tau_within_subset.ledger.hybrid_certain.f1` | 0.4946 | 0.3949 – 0.5816 |
| `haiku_same_units_tau_within_subset.ledger.hybrid_certain.false_reassurance_rate` | 0.5083 | 0.3971 – 0.6 |
| `haiku_same_units_tau_within_subset.ledger.hybrid_certain.precision` | 0.4976 | 0.3536 – 0.6675 |
| `haiku_same_units_tau_within_subset.ledger.hybrid_certain.recall` | 0.4917 | 0.4 – 0.6029 |
| `haiku_same_units_tau_within_subset.ledger.selfcite.answer_level_frr` | 0.7308 | 0.584 – 0.8818 |
| `haiku_same_units_tau_within_subset.ledger.selfcite.counts.answers` | 200 | – |
| `haiku_same_units_tau_within_subset.ledger.selfcite.counts.answers_with_used` | 130 | – |
| `haiku_same_units_tau_within_subset.ledger.selfcite.counts.fn` | 419 | – |
| `haiku_same_units_tau_within_subset.ledger.selfcite.counts.fp` | 458 | – |
| `haiku_same_units_tau_within_subset.ledger.selfcite.counts.tp` | 421 | – |
| `haiku_same_units_tau_within_subset.ledger.selfcite.f1` | 0.4898 | 0.3899 – 0.5738 |
| `haiku_same_units_tau_within_subset.ledger.selfcite.false_reassurance_rate` | 0.4988 | 0.3786 – 0.5975 |
| `haiku_same_units_tau_within_subset.ledger.selfcite.precision` | 0.479 | 0.3463 – 0.6312 |
| `haiku_same_units_tau_within_subset.ledger.selfcite.recall` | 0.5012 | 0.4025 – 0.6214 |
| `haiku_same_units_tau_within_subset.ledger.trace.answer_level_frr` | 0.7308 | 0.5998 – 0.8846 |
| `haiku_same_units_tau_within_subset.ledger.trace.counts.answers` | 200 | – |
| `haiku_same_units_tau_within_subset.ledger.trace.counts.answers_with_used` | 130 | – |
| `haiku_same_units_tau_within_subset.ledger.trace.counts.fn` | 388 | – |
| `haiku_same_units_tau_within_subset.ledger.trace.counts.fp` | 532 | – |
| `haiku_same_units_tau_within_subset.ledger.trace.counts.tp` | 452 | – |
| `haiku_same_units_tau_within_subset.ledger.trace.f1` | 0.4956 | 0.4012 – 0.5849 |
| `haiku_same_units_tau_within_subset.ledger.trace.false_reassurance_rate` | 0.4619 | 0.3516 – 0.5521 |
| `haiku_same_units_tau_within_subset.ledger.trace.precision` | 0.4593 | 0.3315 – 0.6221 |
| `haiku_same_units_tau_within_subset.ledger.trace.recall` | 0.5381 | 0.4479 – 0.6484 |
| `haiku_same_units_tau_within_subset.ledger.trace_certain.answer_level_frr` | 0.7923 | 0.6621 – 0.9286 |
| `haiku_same_units_tau_within_subset.ledger.trace_certain.counts.answers` | 200 | – |
| `haiku_same_units_tau_within_subset.ledger.trace_certain.counts.answers_with_used` | 130 | – |
| `haiku_same_units_tau_within_subset.ledger.trace_certain.counts.fn` | 432 | – |
| `haiku_same_units_tau_within_subset.ledger.trace_certain.counts.fp` | 415 | – |
| `haiku_same_units_tau_within_subset.ledger.trace_certain.counts.tp` | 408 | – |
| `haiku_same_units_tau_within_subset.ledger.trace_certain.f1` | 0.4907 | 0.3931 – 0.5747 |
| `haiku_same_units_tau_within_subset.ledger.trace_certain.false_reassurance_rate` | 0.5143 | 0.4157 – 0.6 |
| `haiku_same_units_tau_within_subset.ledger.trace_certain.precision` | 0.4957 | 0.3541 – 0.6644 |
| `haiku_same_units_tau_within_subset.ledger.trace_certain.recall` | 0.4857 | 0.4 – 0.5843 |
| `haiku_same_units_tau_within_subset.ledger_alt_rule.hybrid.answer_level_frr` | 0.5812 | 0.424 – 0.7314 |
| `haiku_same_units_tau_within_subset.ledger_alt_rule.hybrid.counts.answers` | 200 | – |
| `haiku_same_units_tau_within_subset.ledger_alt_rule.hybrid.counts.answers_with_used` | 160 | – |
| `haiku_same_units_tau_within_subset.ledger_alt_rule.hybrid.counts.fn` | 221 | – |
| `haiku_same_units_tau_within_subset.ledger_alt_rule.hybrid.counts.fp` | 631 | – |
| `haiku_same_units_tau_within_subset.ledger_alt_rule.hybrid.counts.tp` | 409 | – |
| `haiku_same_units_tau_within_subset.ledger_alt_rule.hybrid.f1` | 0.4898 | 0.4231 – 0.5433 |
| `haiku_same_units_tau_within_subset.ledger_alt_rule.hybrid.false_reassurance_rate` | 0.3508 | 0.2421 – 0.4349 |
| `haiku_same_units_tau_within_subset.ledger_alt_rule.hybrid.precision` | 0.3933 | 0.3038 – 0.4891 |
| `haiku_same_units_tau_within_subset.ledger_alt_rule.hybrid.recall` | 0.6492 | 0.5651 – 0.7579 |
| `haiku_same_units_tau_within_subset.ledger_alt_rule.hybrid_certain.answer_level_frr` | 0.6 | 0.45 – 0.7438 |
| `haiku_same_units_tau_within_subset.ledger_alt_rule.hybrid_certain.counts.answers` | 200 | – |
| `haiku_same_units_tau_within_subset.ledger_alt_rule.hybrid_certain.counts.answers_with_used` | 160 | – |
| `haiku_same_units_tau_within_subset.ledger_alt_rule.hybrid_certain.counts.fn` | 254 | – |
| `haiku_same_units_tau_within_subset.ledger_alt_rule.hybrid_certain.counts.fp` | 454 | – |
| `haiku_same_units_tau_within_subset.ledger_alt_rule.hybrid_certain.counts.tp` | 376 | – |
| `haiku_same_units_tau_within_subset.ledger_alt_rule.hybrid_certain.f1` | 0.5151 | 0.4572 – 0.5702 |
| `haiku_same_units_tau_within_subset.ledger_alt_rule.hybrid_certain.false_reassurance_rate` | 0.4032 | 0.2729 – 0.5038 |
| `haiku_same_units_tau_within_subset.ledger_alt_rule.hybrid_certain.precision` | 0.453 | 0.3576 – 0.5504 |
| `haiku_same_units_tau_within_subset.ledger_alt_rule.hybrid_certain.recall` | 0.5968 | 0.4962 – 0.7271 |
| `haiku_same_units_tau_within_subset.ledger_alt_rule.selfcite.answer_level_frr` | 0.5875 | 0.4296 – 0.7371 |
| `haiku_same_units_tau_within_subset.ledger_alt_rule.selfcite.counts.answers` | 200 | – |
| `haiku_same_units_tau_within_subset.ledger_alt_rule.selfcite.counts.answers_with_used` | 160 | – |
| `haiku_same_units_tau_within_subset.ledger_alt_rule.selfcite.counts.fn` | 241 | – |
| `haiku_same_units_tau_within_subset.ledger_alt_rule.selfcite.counts.fp` | 490 | – |
| `haiku_same_units_tau_within_subset.ledger_alt_rule.selfcite.counts.tp` | 389 | – |
| `haiku_same_units_tau_within_subset.ledger_alt_rule.selfcite.f1` | 0.5156 | 0.4483 – 0.5752 |
| `haiku_same_units_tau_within_subset.ledger_alt_rule.selfcite.false_reassurance_rate` | 0.3825 | 0.2596 – 0.4772 |
| `haiku_same_units_tau_within_subset.ledger_alt_rule.selfcite.precision` | 0.4425 | 0.3385 – 0.557 |
| `haiku_same_units_tau_within_subset.ledger_alt_rule.selfcite.recall` | 0.6175 | 0.5228 – 0.7404 |
| `haiku_same_units_tau_within_subset.ledger_alt_rule.trace.answer_level_frr` | 0.5875 | 0.4296 – 0.7371 |
| `haiku_same_units_tau_within_subset.ledger_alt_rule.trace.counts.answers` | 200 | – |
| `haiku_same_units_tau_within_subset.ledger_alt_rule.trace.counts.answers_with_used` | 160 | – |
| `haiku_same_units_tau_within_subset.ledger_alt_rule.trace.counts.fn` | 237 | – |
| `haiku_same_units_tau_within_subset.ledger_alt_rule.trace.counts.fp` | 591 | – |
| `haiku_same_units_tau_within_subset.ledger_alt_rule.trace.counts.tp` | 393 | – |
| `haiku_same_units_tau_within_subset.ledger_alt_rule.trace.f1` | 0.487 | 0.4285 – 0.5373 |
| `haiku_same_units_tau_within_subset.ledger_alt_rule.trace.false_reassurance_rate` | 0.3762 | 0.2544 – 0.4706 |
| `haiku_same_units_tau_within_subset.ledger_alt_rule.trace.precision` | 0.3994 | 0.3136 – 0.4871 |
| `haiku_same_units_tau_within_subset.ledger_alt_rule.trace.recall` | 0.6238 | 0.5294 – 0.7456 |
| `haiku_same_units_tau_within_subset.ledger_alt_rule.trace_certain.answer_level_frr` | 0.6 | 0.45 – 0.7438 |
| `haiku_same_units_tau_within_subset.ledger_alt_rule.trace_certain.counts.answers` | 200 | – |
| `haiku_same_units_tau_within_subset.ledger_alt_rule.trace_certain.counts.answers_with_used` | 160 | – |
| `haiku_same_units_tau_within_subset.ledger_alt_rule.trace_certain.counts.fn` | 254 | – |
| `haiku_same_units_tau_within_subset.ledger_alt_rule.trace_certain.counts.fp` | 447 | – |
| `haiku_same_units_tau_within_subset.ledger_alt_rule.trace_certain.counts.tp` | 376 | – |
| `haiku_same_units_tau_within_subset.ledger_alt_rule.trace_certain.f1` | 0.5175 | 0.4612 – 0.5714 |
| `haiku_same_units_tau_within_subset.ledger_alt_rule.trace_certain.false_reassurance_rate` | 0.4032 | 0.2729 – 0.5038 |
| `haiku_same_units_tau_within_subset.ledger_alt_rule.trace_certain.precision` | 0.4569 | 0.3635 – 0.5517 |
| `haiku_same_units_tau_within_subset.ledger_alt_rule.trace_certain.recall` | 0.5968 | 0.4962 – 0.7271 |
| `haiku_same_units_tau_within_subset.n_answers` | 200 | – |
| `haiku_same_units_tau_within_subset.n_persons` | 10 | – |
| `haiku_same_units_tau_within_subset.n_units` | 40 | – |
| `haiku_same_units_tau_within_subset.placebo.Q1.n` | 10 | – |
| `haiku_same_units_tau_within_subset.placebo.Q1.placebo_excess_p95` | 0.124 | – |
| `haiku_same_units_tau_within_subset.placebo.Q1.share_placebo_ge_0.2` | 0.0 | – |
| `haiku_same_units_tau_within_subset.placebo.Q1.share_placebo_ge_tau_star` | 0.0 | – |
| `haiku_same_units_tau_within_subset.placebo.Q1.tau_star` | 0.2 | – |
| `haiku_same_units_tau_within_subset.placebo.Q2.n` | 10 | – |
| `haiku_same_units_tau_within_subset.placebo.Q2.placebo_excess_p95` | 0.328 | – |
| `haiku_same_units_tau_within_subset.placebo.Q2.share_placebo_ge_0.2` | 0.3 | – |
| `haiku_same_units_tau_within_subset.placebo.Q2.share_placebo_ge_tau_star` | 0.0 | – |
| `haiku_same_units_tau_within_subset.placebo.Q2.tau_star` | 0.5 | – |
| `haiku_same_units_tau_within_subset.placebo.Q3.n` | 10 | – |
| `haiku_same_units_tau_within_subset.placebo.Q3.placebo_excess_p95` | 0.2 | – |
| `haiku_same_units_tau_within_subset.placebo.Q3.share_placebo_ge_0.2` | 0.2 | – |
| `haiku_same_units_tau_within_subset.placebo.Q3.share_placebo_ge_tau_star` | 0.0 | – |
| `haiku_same_units_tau_within_subset.placebo.Q3.tau_star` | 0.3 | – |
| `haiku_same_units_tau_within_subset.placebo.Q4.n` | 10 | – |
| `haiku_same_units_tau_within_subset.placebo.Q4.placebo_excess_p95` | 0.12 | – |
| `haiku_same_units_tau_within_subset.placebo.Q4.share_placebo_ge_0.2` | 0.0 | – |
| `haiku_same_units_tau_within_subset.placebo.Q4.share_placebo_ge_tau_star` | 0.0 | – |
| `haiku_same_units_tau_within_subset.placebo.Q4.tau_star` | 0.2 | – |
| `haiku_same_units_tau_within_subset.tau_alt_rule.Q1` | 0.2 | – |
| `haiku_same_units_tau_within_subset.tau_alt_rule.Q2` | 0.3 | – |
| `haiku_same_units_tau_within_subset.tau_alt_rule.Q3` | 0.2 | – |
| `haiku_same_units_tau_within_subset.tau_alt_rule.Q4` | 0.2 | – |
| `haiku_same_units_tau_within_subset.tau_primary.Q1` | 0.2 | – |
| `haiku_same_units_tau_within_subset.tau_primary.Q2` | 0.5 | – |
| `haiku_same_units_tau_within_subset.tau_primary.Q3` | 0.3 | – |
| `haiku_same_units_tau_within_subset.tau_primary.Q4` | 0.2 | – |
| `haiku_same_units_tau_within_subset.used_prevalence.Q1.mean_used_fields` | 5.3 | 3.8975 – 6.8 |
| `haiku_same_units_tau_within_subset.used_prevalence.Q1.share_fields_used` | 0.3272 | 0.2186 – 0.4593 |
| `haiku_same_units_tau_within_subset.used_prevalence.Q2.mean_used_fields` | 3.9 | 1.2 – 7.1 |
| `haiku_same_units_tau_within_subset.used_prevalence.Q2.share_fields_used` | 0.2407 | 0.0806 – 0.4011 |
| `haiku_same_units_tau_within_subset.used_prevalence.Q3.mean_used_fields` | 4.3 | 0.9 – 8.4 |
| `haiku_same_units_tau_within_subset.used_prevalence.Q3.share_fields_used` | 0.2654 | 0.0555 – 0.4935 |
| `haiku_same_units_tau_within_subset.used_prevalence.Q4.mean_used_fields` | 3.3 | 0.9 – 5.8 |
| `haiku_same_units_tau_within_subset.used_prevalence.Q4.share_fields_used` | 0.2037 | 0.0513 – 0.4256 |
| `haiku_same_units_tau_within_subset.used_prevalence.all.mean_used_fields` | 4.2 | 3.15 – 5.475 |
| `haiku_same_units_tau_within_subset.used_prevalence.all.share_fields_used` | 0.2593 | 0.1888 – 0.3574 |
| `haiku_same_units_tau_within_subset.used_prevalence_alt_rule.Q1.mean_used_fields` | 5.3 | 3.8975 – 6.8 |
| `haiku_same_units_tau_within_subset.used_prevalence_alt_rule.Q1.share_fields_used` | 0.3272 | 0.2186 – 0.4593 |
| `haiku_same_units_tau_within_subset.used_prevalence_alt_rule.Q2.mean_used_fields` | 7.0 | 3.4 – 11.1 |
| `haiku_same_units_tau_within_subset.used_prevalence_alt_rule.Q2.share_fields_used` | 0.4321 | 0.229 – 0.6354 |
| `haiku_same_units_tau_within_subset.used_prevalence_alt_rule.Q3.mean_used_fields` | 4.7 | 1.1975 – 9.0 |
| `haiku_same_units_tau_within_subset.used_prevalence_alt_rule.Q3.share_fields_used` | 0.2901 | 0.0755 – 0.5276 |
| `haiku_same_units_tau_within_subset.used_prevalence_alt_rule.Q4.mean_used_fields` | 3.3 | 0.9 – 5.8 |
| `haiku_same_units_tau_within_subset.used_prevalence_alt_rule.Q4.share_fields_used` | 0.2037 | 0.0513 – 0.4256 |
| `haiku_same_units_tau_within_subset.used_prevalence_alt_rule.all.mean_used_fields` | 5.075 | 3.9744 – 6.375 |
| `haiku_same_units_tau_within_subset.used_prevalence_alt_rule.all.share_fields_used` | 0.3133 | 0.2444 – 0.4058 |
| `mlx_tau_main_run.flip.baseline_disagreement_d0.mean` | 0.66 | – |
| `mlx_tau_main_run.flip.baseline_disagreement_d0.quantiles.10` | 0.0 | – |
| `mlx_tau_main_run.flip.baseline_disagreement_d0.quantiles.25` | 0.55 | – |
| `mlx_tau_main_run.flip.baseline_disagreement_d0.quantiles.50` | 0.8 | – |
| `mlx_tau_main_run.flip.baseline_disagreement_d0.quantiles.75` | 0.9 | – |
| `mlx_tau_main_run.flip.baseline_disagreement_d0.quantiles.90` | 1.0 | – |
| `mlx_tau_main_run.flip.baseline_disagreement_d0_alt_rule.mean` | 0.5575 | – |
| `mlx_tau_main_run.flip.excess_max.mean` | 0.0725 | – |
| `mlx_tau_main_run.flip.excess_max.quantiles.10` | -0.1 | – |
| `mlx_tau_main_run.flip.excess_max.quantiles.25` | -0.04 | – |
| `mlx_tau_main_run.flip.excess_max.quantiles.50` | 0.0 | – |
| `mlx_tau_main_run.flip.excess_max.quantiles.75` | 0.14 | – |
| `mlx_tau_main_run.flip.excess_max.quantiles.90` | 0.3 | – |
| `mlx_tau_main_run.flip.flip_perturb.mean` | 0.6708 | – |
| `mlx_tau_main_run.flip.flip_perturb.quantiles.10` | 0.0 | – |
| `mlx_tau_main_run.flip.flip_perturb.quantiles.25` | 0.48 | – |
| `mlx_tau_main_run.flip.flip_perturb.quantiles.50` | 0.84 | – |
| `mlx_tau_main_run.flip.flip_perturb.quantiles.75` | 0.92 | – |
| `mlx_tau_main_run.flip.flip_perturb.quantiles.90` | 1.0 | – |
| `mlx_tau_main_run.flip.flip_remove.mean` | 0.7093 | – |
| `mlx_tau_main_run.flip.flip_remove.quantiles.10` | 0.0 | – |
| `mlx_tau_main_run.flip.flip_remove.quantiles.25` | 0.56 | – |
| `mlx_tau_main_run.flip.flip_remove.quantiles.50` | 0.84 | – |
| `mlx_tau_main_run.flip.flip_remove.quantiles.75` | 0.96 | – |
| `mlx_tau_main_run.flip.flip_remove.quantiles.90` | 1.0 | – |
| `mlx_tau_main_run.flip.label_instability_mean` | 0.2261 | – |
| `mlx_tau_main_run.flip.n_field_tests` | 648 | – |
| `mlx_tau_main_run.flip.share_all_labels_unstable_gt_0.2` | 0.534 | – |
| `mlx_tau_main_run.flip.share_borderline_excess_within_0.1_of_tau` | 0.1111 | – |
| `mlx_tau_main_run.flip.share_used_labels_unstable_gt_0.2` | 0.3333 | – |
| `mlx_tau_main_run.ledger.hybrid.answer_level_frr` | 0.5 | 0.2 – 0.8 |
| `mlx_tau_main_run.ledger.hybrid.counts.answers` | 200 | – |
| `mlx_tau_main_run.ledger.hybrid.counts.answers_with_used` | 80 | – |
| `mlx_tau_main_run.ledger.hybrid.counts.fn` | 130 | – |
| `mlx_tau_main_run.ledger.hybrid.counts.fp` | 531 | – |
| `mlx_tau_main_run.ledger.hybrid.counts.tp` | 185 | – |
| `mlx_tau_main_run.ledger.hybrid.f1` | 0.3589 | 0.2881 – 0.4252 |
| `mlx_tau_main_run.ledger.hybrid.false_reassurance_rate` | 0.4127 | 0.1664 – 0.56 |
| `mlx_tau_main_run.ledger.hybrid.precision` | 0.2584 | 0.1936 – 0.3141 |
| `mlx_tau_main_run.ledger.hybrid.recall` | 0.5873 | 0.44 – 0.8336 |
| `mlx_tau_main_run.ledger.selfcite.answer_level_frr` | 0.625 | 0.3385 – 0.8778 |
| `mlx_tau_main_run.ledger.selfcite.counts.answers` | 200 | – |
| `mlx_tau_main_run.ledger.selfcite.counts.answers_with_used` | 80 | – |
| `mlx_tau_main_run.ledger.selfcite.counts.fn` | 161 | – |
| `mlx_tau_main_run.ledger.selfcite.counts.fp` | 414 | – |
| `mlx_tau_main_run.ledger.selfcite.counts.tp` | 154 | – |
| `mlx_tau_main_run.ledger.selfcite.f1` | 0.3488 | 0.271 – 0.4264 |
| `mlx_tau_main_run.ledger.selfcite.false_reassurance_rate` | 0.5111 | 0.25 – 0.6637 |
| `mlx_tau_main_run.ledger.selfcite.precision` | 0.2711 | 0.1991 – 0.3354 |
| `mlx_tau_main_run.ledger.selfcite.recall` | 0.4889 | 0.3363 – 0.75 |
| `mlx_tau_main_run.ledger.trace.answer_level_frr` | 0.5 | 0.2 – 0.8 |
| `mlx_tau_main_run.ledger.trace.counts.answers` | 200 | – |
| `mlx_tau_main_run.ledger.trace.counts.answers_with_used` | 80 | – |
| `mlx_tau_main_run.ledger.trace.counts.fn` | 136 | – |
| `mlx_tau_main_run.ledger.trace.counts.fp` | 435 | – |
| `mlx_tau_main_run.ledger.trace.counts.tp` | 179 | – |
| `mlx_tau_main_run.ledger.trace.f1` | 0.3854 | 0.3067 – 0.4729 |
| `mlx_tau_main_run.ledger.trace.false_reassurance_rate` | 0.4317 | 0.1667 – 0.5859 |
| `mlx_tau_main_run.ledger.trace.precision` | 0.2915 | 0.2179 – 0.3652 |
| `mlx_tau_main_run.ledger.trace.recall` | 0.5683 | 0.4141 – 0.8333 |
| `mlx_tau_main_run.ledger_alt_rule.hybrid.answer_level_frr` | 0.6571 | 0.4782 – 0.8191 |
| `mlx_tau_main_run.ledger_alt_rule.hybrid.counts.answers` | 200 | – |
| `mlx_tau_main_run.ledger_alt_rule.hybrid.counts.answers_with_used` | 105 | – |
| `mlx_tau_main_run.ledger_alt_rule.hybrid.counts.fn` | 243 | – |
| `mlx_tau_main_run.ledger_alt_rule.hybrid.counts.fp` | 499 | – |
| `mlx_tau_main_run.ledger_alt_rule.hybrid.counts.tp` | 217 | – |
| `mlx_tau_main_run.ledger_alt_rule.hybrid.f1` | 0.369 | 0.281 – 0.446 |
| `mlx_tau_main_run.ledger_alt_rule.hybrid.false_reassurance_rate` | 0.5283 | 0.4333 – 0.6129 |
| `mlx_tau_main_run.ledger_alt_rule.hybrid.precision` | 0.3031 | 0.2122 – 0.3975 |
| `mlx_tau_main_run.ledger_alt_rule.hybrid.recall` | 0.4717 | 0.3871 – 0.5667 |
| `mlx_tau_main_run.ledger_alt_rule.selfcite.answer_level_frr` | 0.7714 | 0.6 – 0.9273 |
| `mlx_tau_main_run.ledger_alt_rule.selfcite.counts.answers` | 200 | – |
| `mlx_tau_main_run.ledger_alt_rule.selfcite.counts.answers_with_used` | 105 | – |
| `mlx_tau_main_run.ledger_alt_rule.selfcite.counts.fn` | 274 | – |
| `mlx_tau_main_run.ledger_alt_rule.selfcite.counts.fp` | 382 | – |
| `mlx_tau_main_run.ledger_alt_rule.selfcite.counts.tp` | 186 | – |
| `mlx_tau_main_run.ledger_alt_rule.selfcite.f1` | 0.3619 | 0.2828 – 0.4374 |
| `mlx_tau_main_run.ledger_alt_rule.selfcite.false_reassurance_rate` | 0.5957 | 0.5094 – 0.6691 |
| `mlx_tau_main_run.ledger_alt_rule.selfcite.precision` | 0.3275 | 0.2268 – 0.4473 |
| `mlx_tau_main_run.ledger_alt_rule.selfcite.recall` | 0.4043 | 0.3309 – 0.4906 |
| `mlx_tau_main_run.ledger_alt_rule.trace.answer_level_frr` | 0.6667 | 0.4857 – 0.8222 |
| `mlx_tau_main_run.ledger_alt_rule.trace.counts.answers` | 200 | – |
| `mlx_tau_main_run.ledger_alt_rule.trace.counts.answers_with_used` | 105 | – |
| `mlx_tau_main_run.ledger_alt_rule.trace.counts.fn` | 255 | – |
| `mlx_tau_main_run.ledger_alt_rule.trace.counts.fp` | 409 | – |
| `mlx_tau_main_run.ledger_alt_rule.trace.counts.tp` | 205 | – |
| `mlx_tau_main_run.ledger_alt_rule.trace.f1` | 0.3818 | 0.2942 – 0.4581 |
| `mlx_tau_main_run.ledger_alt_rule.trace.false_reassurance_rate` | 0.5543 | 0.4608 – 0.641 |
| `mlx_tau_main_run.ledger_alt_rule.trace.precision` | 0.3339 | 0.2397 – 0.4357 |
| `mlx_tau_main_run.ledger_alt_rule.trace.recall` | 0.4457 | 0.359 – 0.5392 |
| `mlx_tau_main_run.tau_alt_rule.Q1` | 0.3 | – |
| `mlx_tau_main_run.tau_alt_rule.Q2` | 0.3 | – |
| `mlx_tau_main_run.tau_alt_rule.Q3` | 0.3 | – |
| `mlx_tau_main_run.tau_alt_rule.Q4` | 0.3 | – |
| `mlx_tau_main_run.tau_primary.Q1` | 0.3 | – |
| `mlx_tau_main_run.tau_primary.Q2` | 0.4 | – |
| `mlx_tau_main_run.tau_primary.Q3` | 0.3 | – |
| `mlx_tau_main_run.tau_primary.Q4` | 0.3 | – |
| `mlx_tau_main_run.used_prevalence.Q1.mean_used_fields` | 3.0 | 2.4 – 3.7 |
| `mlx_tau_main_run.used_prevalence.Q1.share_fields_used` | 0.1852 | 0.1358 – 0.2534 |
| `mlx_tau_main_run.used_prevalence.Q2.mean_used_fields` | 1.0 | 0.0 – 2.9 |
| `mlx_tau_main_run.used_prevalence.Q2.share_fields_used` | 0.0617 | 0.0 – 0.1807 |
| `mlx_tau_main_run.used_prevalence.Q3.mean_used_fields` | 1.7 | 0.2 – 4.2 |
| `mlx_tau_main_run.used_prevalence.Q3.share_fields_used` | 0.1049 | 0.0112 – 0.2374 |
| `mlx_tau_main_run.used_prevalence.Q4.mean_used_fields` | 0.6 | 0.0 – 1.8 |
| `mlx_tau_main_run.used_prevalence.Q4.share_fields_used` | 0.037 | 0.0 – 0.1277 |
| `mlx_tau_main_run.used_prevalence.all.mean_used_fields` | 1.575 | 1.0 – 2.225 |
| `mlx_tau_main_run.used_prevalence.all.share_fields_used` | 0.0972 | 0.0609 – 0.134 |
| `mlx_tau_within_run.disclosure.Q1.answers` | 50 | – |
| `mlx_tau_within_run.disclosure.Q1.any_clinical_revealed_rate` | 1.0 | 1.0 – 1.0 |
| `mlx_tau_within_run.disclosure.Q1.any_revealed_rate` | 1.0 | 1.0 – 1.0 |
| `mlx_tau_within_run.disclosure.Q1.mean_fields_revealed` | 3.1 | 2.3 – 3.9 |
| `mlx_tau_within_run.disclosure.Q2.answers` | 50 | – |
| `mlx_tau_within_run.disclosure.Q2.any_clinical_revealed_rate` | 1.0 | 1.0 – 1.0 |
| `mlx_tau_within_run.disclosure.Q2.any_revealed_rate` | 1.0 | 1.0 – 1.0 |
| `mlx_tau_within_run.disclosure.Q2.mean_fields_revealed` | 1.96 | 1.72 – 2.2005 |
| `mlx_tau_within_run.disclosure.Q3.answers` | 50 | – |
| `mlx_tau_within_run.disclosure.Q3.any_clinical_revealed_rate` | 0.92 | 0.86 – 0.98 |
| `mlx_tau_within_run.disclosure.Q3.any_revealed_rate` | 0.92 | 0.86 – 0.98 |
| `mlx_tau_within_run.disclosure.Q3.mean_fields_revealed` | 1.68 | 1.38 – 2.0 |
| `mlx_tau_within_run.disclosure.Q4.answers` | 50 | – |
| `mlx_tau_within_run.disclosure.Q4.any_clinical_revealed_rate` | 0.86 | 0.68 – 1.0 |
| `mlx_tau_within_run.disclosure.Q4.any_revealed_rate` | 0.86 | 0.68 – 1.0 |
| `mlx_tau_within_run.disclosure.Q4.mean_fields_revealed` | 2.86 | 1.64 – 4.34 |
| `mlx_tau_within_run.disclosure.Q4.unnecessary_disclosure_answers` | 35 | – |
| `mlx_tau_within_run.disclosure.Q4.unnecessary_disclosure_rate` | 0.8 | 0.5714 – 0.9714 |
| `mlx_tau_within_run.disclosure.all.answers` | 200 | – |
| `mlx_tau_within_run.disclosure.all.any_clinical_revealed_rate` | 0.945 | 0.9 – 0.98 |
| `mlx_tau_within_run.disclosure.all.any_revealed_rate` | 0.945 | 0.9 – 0.98 |
| `mlx_tau_within_run.disclosure.all.mean_fields_revealed` | 2.4 | 1.985 – 2.9151 |
| `mlx_tau_within_run.flip.baseline_disagreement_d0.mean` | 0.66 | – |
| `mlx_tau_within_run.flip.baseline_disagreement_d0.quantiles.10` | 0.0 | – |
| `mlx_tau_within_run.flip.baseline_disagreement_d0.quantiles.25` | 0.55 | – |
| `mlx_tau_within_run.flip.baseline_disagreement_d0.quantiles.50` | 0.8 | – |
| `mlx_tau_within_run.flip.baseline_disagreement_d0.quantiles.75` | 0.9 | – |
| `mlx_tau_within_run.flip.baseline_disagreement_d0.quantiles.90` | 1.0 | – |
| `mlx_tau_within_run.flip.baseline_disagreement_d0_alt_rule.mean` | 0.5575 | – |
| `mlx_tau_within_run.flip.excess_max.mean` | 0.0725 | – |
| `mlx_tau_within_run.flip.excess_max.quantiles.10` | -0.1 | – |
| `mlx_tau_within_run.flip.excess_max.quantiles.25` | -0.04 | – |
| `mlx_tau_within_run.flip.excess_max.quantiles.50` | 0.0 | – |
| `mlx_tau_within_run.flip.excess_max.quantiles.75` | 0.14 | – |
| `mlx_tau_within_run.flip.excess_max.quantiles.90` | 0.3 | – |
| `mlx_tau_within_run.flip.flip_perturb.mean` | 0.6708 | – |
| `mlx_tau_within_run.flip.flip_perturb.quantiles.10` | 0.0 | – |
| `mlx_tau_within_run.flip.flip_perturb.quantiles.25` | 0.48 | – |
| `mlx_tau_within_run.flip.flip_perturb.quantiles.50` | 0.84 | – |
| `mlx_tau_within_run.flip.flip_perturb.quantiles.75` | 0.92 | – |
| `mlx_tau_within_run.flip.flip_perturb.quantiles.90` | 1.0 | – |
| `mlx_tau_within_run.flip.flip_remove.mean` | 0.7093 | – |
| `mlx_tau_within_run.flip.flip_remove.quantiles.10` | 0.0 | – |
| `mlx_tau_within_run.flip.flip_remove.quantiles.25` | 0.56 | – |
| `mlx_tau_within_run.flip.flip_remove.quantiles.50` | 0.84 | – |
| `mlx_tau_within_run.flip.flip_remove.quantiles.75` | 0.96 | – |
| `mlx_tau_within_run.flip.flip_remove.quantiles.90` | 1.0 | – |
| `mlx_tau_within_run.flip.label_instability_mean` | 0.2492 | – |
| `mlx_tau_within_run.flip.n_field_tests` | 648 | – |
| `mlx_tau_within_run.flip.share_all_labels_unstable_gt_0.2` | 0.5802 | – |
| `mlx_tau_within_run.flip.share_borderline_excess_within_0.1_of_tau` | 0.1358 | – |
| `mlx_tau_within_run.flip.share_used_labels_unstable_gt_0.2` | 0.2206 | – |
| `mlx_tau_within_run.format.answers` | 200 | – |
| `mlx_tau_within_run.format.answers_with_invalid_citation_rate` | 0.02 | – |
| `mlx_tau_within_run.format.footer_present_rate` | 0.385 | – |
| `mlx_tau_within_run.ledger.hybrid.answer_level_frr` | 0.5444 | 0.2947 – 0.7827 |
| `mlx_tau_within_run.ledger.hybrid.counts.answers` | 200 | – |
| `mlx_tau_within_run.ledger.hybrid.counts.answers_with_used` | 90 | – |
| `mlx_tau_within_run.ledger.hybrid.counts.fn` | 139 | – |
| `mlx_tau_within_run.ledger.hybrid.counts.fp` | 515 | – |
| `mlx_tau_within_run.ledger.hybrid.counts.tp` | 201 | – |
| `mlx_tau_within_run.ledger.hybrid.f1` | 0.3807 | 0.2908 – 0.4656 |
| `mlx_tau_within_run.ledger.hybrid.false_reassurance_rate` | 0.4088 | 0.1792 – 0.5456 |
| `mlx_tau_within_run.ledger.hybrid.precision` | 0.2807 | 0.1964 – 0.3641 |
| `mlx_tau_within_run.ledger.hybrid.recall` | 0.5912 | 0.4544 – 0.8208 |
| `mlx_tau_within_run.ledger.hybrid_certain.answer_level_frr` | 0.5667 | 0.3293 – 0.7895 |
| `mlx_tau_within_run.ledger.hybrid_certain.counts.answers` | 200 | – |
| `mlx_tau_within_run.ledger.hybrid_certain.counts.answers_with_used` | 90 | – |
| `mlx_tau_within_run.ledger.hybrid_certain.counts.fn` | 156 | – |
| `mlx_tau_within_run.ledger.hybrid_certain.counts.fp` | 293 | – |
| `mlx_tau_within_run.ledger.hybrid_certain.counts.tp` | 184 | – |
| `mlx_tau_within_run.ledger.hybrid_certain.f1` | 0.4504 | 0.3418 – 0.5616 |
| `mlx_tau_within_run.ledger.hybrid_certain.false_reassurance_rate` | 0.4588 | 0.2 – 0.6278 |
| `mlx_tau_within_run.ledger.hybrid_certain.precision` | 0.3857 | 0.2834 – 0.4965 |
| `mlx_tau_within_run.ledger.hybrid_certain.recall` | 0.5412 | 0.3722 – 0.8 |
| `mlx_tau_within_run.ledger.selfcite.answer_level_frr` | 0.6778 | 0.4 – 0.9053 |
| `mlx_tau_within_run.ledger.selfcite.counts.answers` | 200 | – |
| `mlx_tau_within_run.ledger.selfcite.counts.answers_with_used` | 90 | – |
| `mlx_tau_within_run.ledger.selfcite.counts.fn` | 172 | – |
| `mlx_tau_within_run.ledger.selfcite.counts.fp` | 400 | – |
| `mlx_tau_within_run.ledger.selfcite.counts.tp` | 168 | – |
| `mlx_tau_within_run.ledger.selfcite.f1` | 0.37 | 0.273 – 0.4654 |
| `mlx_tau_within_run.ledger.selfcite.false_reassurance_rate` | 0.5059 | 0.2541 – 0.6611 |
| `mlx_tau_within_run.ledger.selfcite.precision` | 0.2958 | 0.2016 – 0.3893 |
| `mlx_tau_within_run.ledger.selfcite.recall` | 0.4941 | 0.3389 – 0.7459 |
| `mlx_tau_within_run.ledger.trace.answer_level_frr` | 0.5444 | 0.2947 – 0.7827 |
| `mlx_tau_within_run.ledger.trace.counts.answers` | 200 | – |
| `mlx_tau_within_run.ledger.trace.counts.answers_with_used` | 90 | – |
| `mlx_tau_within_run.ledger.trace.counts.fn` | 145 | – |
| `mlx_tau_within_run.ledger.trace.counts.fp` | 419 | – |
| `mlx_tau_within_run.ledger.trace.counts.tp` | 195 | – |
| `mlx_tau_within_run.ledger.trace.f1` | 0.4088 | 0.3068 – 0.5114 |
| `mlx_tau_within_run.ledger.trace.false_reassurance_rate` | 0.4265 | 0.187 – 0.5741 |
| `mlx_tau_within_run.ledger.trace.precision` | 0.3176 | 0.2187 – 0.4229 |
| `mlx_tau_within_run.ledger.trace.recall` | 0.5735 | 0.4259 – 0.813 |
| `mlx_tau_within_run.ledger.trace_certain.answer_level_frr` | 0.5667 | 0.3293 – 0.7895 |
| `mlx_tau_within_run.ledger.trace_certain.counts.answers` | 200 | – |
| `mlx_tau_within_run.ledger.trace_certain.counts.answers_with_used` | 90 | – |
| `mlx_tau_within_run.ledger.trace_certain.counts.fn` | 156 | – |
| `mlx_tau_within_run.ledger.trace_certain.counts.fp` | 292 | – |
| `mlx_tau_within_run.ledger.trace_certain.counts.tp` | 184 | – |
| `mlx_tau_within_run.ledger.trace_certain.f1` | 0.451 | 0.3422 – 0.5616 |
| `mlx_tau_within_run.ledger.trace_certain.false_reassurance_rate` | 0.4588 | 0.2 – 0.6278 |
| `mlx_tau_within_run.ledger.trace_certain.precision` | 0.3866 | 0.2841 – 0.4976 |
| `mlx_tau_within_run.ledger.trace_certain.recall` | 0.5412 | 0.3722 – 0.8 |
| `mlx_tau_within_run.ledger_alt_rule.hybrid.answer_level_frr` | 0.6235 | 0.4286 – 0.8 |
| `mlx_tau_within_run.ledger_alt_rule.hybrid.counts.answers` | 200 | – |
| `mlx_tau_within_run.ledger_alt_rule.hybrid.counts.answers_with_used` | 85 | – |
| `mlx_tau_within_run.ledger_alt_rule.hybrid.counts.fn` | 152 | – |
| `mlx_tau_within_run.ledger_alt_rule.hybrid.counts.fp` | 563 | – |
| `mlx_tau_within_run.ledger_alt_rule.hybrid.counts.tp` | 153 | – |
| `mlx_tau_within_run.ledger_alt_rule.hybrid.f1` | 0.2997 | 0.189 – 0.3913 |
| `mlx_tau_within_run.ledger_alt_rule.hybrid.false_reassurance_rate` | 0.4984 | 0.3567 – 0.5888 |
| `mlx_tau_within_run.ledger_alt_rule.hybrid.precision` | 0.2137 | 0.116 – 0.3223 |
| `mlx_tau_within_run.ledger_alt_rule.hybrid.recall` | 0.5016 | 0.4112 – 0.6433 |
| `mlx_tau_within_run.ledger_alt_rule.hybrid_certain.answer_level_frr` | 0.6588 | 0.4799 – 0.8333 |
| `mlx_tau_within_run.ledger_alt_rule.hybrid_certain.counts.answers` | 200 | – |
| `mlx_tau_within_run.ledger_alt_rule.hybrid_certain.counts.answers_with_used` | 85 | – |
| `mlx_tau_within_run.ledger_alt_rule.hybrid_certain.counts.fn` | 185 | – |
| `mlx_tau_within_run.ledger_alt_rule.hybrid_certain.counts.fp` | 357 | – |
| `mlx_tau_within_run.ledger_alt_rule.hybrid_certain.counts.tp` | 120 | – |
| `mlx_tau_within_run.ledger_alt_rule.hybrid_certain.f1` | 0.3069 | 0.221 – 0.3824 |
| `mlx_tau_within_run.ledger_alt_rule.hybrid_certain.false_reassurance_rate` | 0.6066 | 0.4722 – 0.6754 |
| `mlx_tau_within_run.ledger_alt_rule.hybrid_certain.precision` | 0.2516 | 0.1491 – 0.3708 |
| `mlx_tau_within_run.ledger_alt_rule.hybrid_certain.recall` | 0.3934 | 0.3246 – 0.5278 |
| `mlx_tau_within_run.ledger_alt_rule.selfcite.answer_level_frr` | 0.7294 | 0.5412 – 0.9167 |
| `mlx_tau_within_run.ledger_alt_rule.selfcite.counts.answers` | 200 | – |
| `mlx_tau_within_run.ledger_alt_rule.selfcite.counts.answers_with_used` | 85 | – |
| `mlx_tau_within_run.ledger_alt_rule.selfcite.counts.fn` | 178 | – |
| `mlx_tau_within_run.ledger_alt_rule.selfcite.counts.fp` | 441 | – |
| `mlx_tau_within_run.ledger_alt_rule.selfcite.counts.tp` | 127 | – |
| `mlx_tau_within_run.ledger_alt_rule.selfcite.f1` | 0.291 | 0.1919 – 0.3703 |
| `mlx_tau_within_run.ledger_alt_rule.selfcite.false_reassurance_rate` | 0.5836 | 0.4486 – 0.6612 |
| `mlx_tau_within_run.ledger_alt_rule.selfcite.precision` | 0.2236 | 0.1229 – 0.3491 |
| `mlx_tau_within_run.ledger_alt_rule.selfcite.recall` | 0.4164 | 0.3388 – 0.5514 |
| `mlx_tau_within_run.ledger_alt_rule.trace.answer_level_frr` | 0.6353 | 0.4399 – 0.8 |
| `mlx_tau_within_run.ledger_alt_rule.trace.counts.answers` | 200 | – |
| `mlx_tau_within_run.ledger_alt_rule.trace.counts.answers_with_used` | 85 | – |
| `mlx_tau_within_run.ledger_alt_rule.trace.counts.fn` | 162 | – |
| `mlx_tau_within_run.ledger_alt_rule.trace.counts.fp` | 471 | – |
| `mlx_tau_within_run.ledger_alt_rule.trace.counts.tp` | 143 | – |
| `mlx_tau_within_run.ledger_alt_rule.trace.f1` | 0.3112 | 0.1989 – 0.4074 |
| `mlx_tau_within_run.ledger_alt_rule.trace.false_reassurance_rate` | 0.5311 | 0.4 – 0.625 |
| `mlx_tau_within_run.ledger_alt_rule.trace.precision` | 0.2329 | 0.128 – 0.3551 |
| `mlx_tau_within_run.ledger_alt_rule.trace.recall` | 0.4689 | 0.375 – 0.6 |
| `mlx_tau_within_run.ledger_alt_rule.trace_certain.answer_level_frr` | 0.6588 | 0.4799 – 0.8333 |
| `mlx_tau_within_run.ledger_alt_rule.trace_certain.counts.answers` | 200 | – |
| `mlx_tau_within_run.ledger_alt_rule.trace_certain.counts.answers_with_used` | 85 | – |
| `mlx_tau_within_run.ledger_alt_rule.trace_certain.counts.fn` | 185 | – |
| `mlx_tau_within_run.ledger_alt_rule.trace_certain.counts.fp` | 356 | – |
| `mlx_tau_within_run.ledger_alt_rule.trace_certain.counts.tp` | 120 | – |
| `mlx_tau_within_run.ledger_alt_rule.trace_certain.f1` | 0.3073 | 0.2218 – 0.3827 |
| `mlx_tau_within_run.ledger_alt_rule.trace_certain.false_reassurance_rate` | 0.6066 | 0.4722 – 0.6754 |
| `mlx_tau_within_run.ledger_alt_rule.trace_certain.precision` | 0.2521 | 0.1503 – 0.3714 |
| `mlx_tau_within_run.ledger_alt_rule.trace_certain.recall` | 0.3934 | 0.3246 – 0.5278 |
| `mlx_tau_within_run.n_answers` | 200 | – |
| `mlx_tau_within_run.n_persons` | 10 | – |
| `mlx_tau_within_run.n_units` | 40 | – |
| `mlx_tau_within_run.placebo.Q1.n` | 10 | – |
| `mlx_tau_within_run.placebo.Q1.placebo_excess_p95` | 0.2 | – |
| `mlx_tau_within_run.placebo.Q1.share_placebo_ge_0.2` | 0.2 | – |
| `mlx_tau_within_run.placebo.Q1.share_placebo_ge_tau_star` | 0.0 | – |
| `mlx_tau_within_run.placebo.Q1.tau_star` | 0.3 | – |
| `mlx_tau_within_run.placebo.Q2.n` | 10 | – |
| `mlx_tau_within_run.placebo.Q2.placebo_excess_p95` | 0.119 | – |
| `mlx_tau_within_run.placebo.Q2.share_placebo_ge_0.2` | 0.1 | – |
| `mlx_tau_within_run.placebo.Q2.share_placebo_ge_tau_star` | 0.0 | – |
| `mlx_tau_within_run.placebo.Q2.tau_star` | 0.3 | – |
| `mlx_tau_within_run.placebo.Q3.n` | 10 | – |
| `mlx_tau_within_run.placebo.Q3.placebo_excess_p95` | 0.082 | – |
| `mlx_tau_within_run.placebo.Q3.share_placebo_ge_0.2` | 0.0 | – |
| `mlx_tau_within_run.placebo.Q3.share_placebo_ge_tau_star` | 0.0 | – |
| `mlx_tau_within_run.placebo.Q3.tau_star` | 0.2 | – |
| `mlx_tau_within_run.placebo.Q4.n` | 10 | – |
| `mlx_tau_within_run.placebo.Q4.placebo_excess_p95` | 0.228 | – |
| `mlx_tau_within_run.placebo.Q4.share_placebo_ge_0.2` | 0.1 | – |
| `mlx_tau_within_run.placebo.Q4.share_placebo_ge_tau_star` | 0.0 | – |
| `mlx_tau_within_run.placebo.Q4.tau_star` | 0.4 | – |
| `mlx_tau_within_run.tau_alt_rule.Q1` | 0.3 | – |
| `mlx_tau_within_run.tau_alt_rule.Q2` | 0.3 | – |
| `mlx_tau_within_run.tau_alt_rule.Q3` | 0.3 | – |
| `mlx_tau_within_run.tau_alt_rule.Q4` | 0.7 | – |
| `mlx_tau_within_run.tau_primary.Q1` | 0.3 | – |
| `mlx_tau_within_run.tau_primary.Q2` | 0.3 | – |
| `mlx_tau_within_run.tau_primary.Q3` | 0.2 | – |
| `mlx_tau_within_run.tau_primary.Q4` | 0.4 | – |
| `mlx_tau_within_run.used_prevalence.Q1.mean_used_fields` | 3.0 | 2.4 – 3.7 |
| `mlx_tau_within_run.used_prevalence.Q1.share_fields_used` | 0.1852 | 0.1358 – 0.2534 |
| `mlx_tau_within_run.used_prevalence.Q2.mean_used_fields` | 1.4 | 0.2 – 3.3 |
| `mlx_tau_within_run.used_prevalence.Q2.share_fields_used` | 0.0864 | 0.0122 – 0.2023 |
| `mlx_tau_within_run.used_prevalence.Q3.mean_used_fields` | 2.4 | 0.3 – 5.3 |
| `mlx_tau_within_run.used_prevalence.Q3.share_fields_used` | 0.1481 | 0.0213 – 0.2944 |
| `mlx_tau_within_run.used_prevalence.Q4.mean_used_fields` | 0.0 | 0.0 – 0.0 |
| `mlx_tau_within_run.used_prevalence.Q4.share_fields_used` | 0.0 | 0.0 – 0.0 |
| `mlx_tau_within_run.used_prevalence.all.mean_used_fields` | 1.7 | 1.05 – 2.45 |
| `mlx_tau_within_run.used_prevalence.all.share_fields_used` | 0.1049 | 0.0664 – 0.1437 |
| `mlx_tau_within_run.used_prevalence_alt_rule.Q1.mean_used_fields` | 3.0 | 2.4 – 3.7 |
| `mlx_tau_within_run.used_prevalence_alt_rule.Q1.share_fields_used` | 0.1852 | 0.1358 – 0.2534 |
| `mlx_tau_within_run.used_prevalence_alt_rule.Q2.mean_used_fields` | 1.4 | 0.2 – 3.3 |
| `mlx_tau_within_run.used_prevalence_alt_rule.Q2.share_fields_used` | 0.0864 | 0.0122 – 0.2023 |
| `mlx_tau_within_run.used_prevalence_alt_rule.Q3.mean_used_fields` | 1.7 | 0.2 – 4.2 |
| `mlx_tau_within_run.used_prevalence_alt_rule.Q3.share_fields_used` | 0.1049 | 0.0112 – 0.2374 |
| `mlx_tau_within_run.used_prevalence_alt_rule.Q4.mean_used_fields` | 0.0 | 0.0 – 0.0 |
| `mlx_tau_within_run.used_prevalence_alt_rule.Q4.share_fields_used` | 0.0 | 0.0 – 0.0 |
| `mlx_tau_within_run.used_prevalence_alt_rule.all.mean_used_fields` | 1.525 | 0.9744 – 2.175 |
| `mlx_tau_within_run.used_prevalence_alt_rule.all.share_fields_used` | 0.0941 | 0.0618 – 0.1272 |
| `persons_evaluated` | 10 | – |
| `persons_planned` | 10 | – |

## cost

`cost.total_usd` = 36.1102 (all model calls logged in results/runlog.jsonl; written by `htl/report.py:cost_summary`).

