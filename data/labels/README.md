# Human labels for validating the change rule

`judge_pairs.csv` is produced by `python -m htl.cli label-pairs --tag <run>`. It holds 50 pairs of
twin answers to the same question for the same (synthetic) person.

**Fill in `material_change` for every row (1 or 0), without looking at any other file:**

- `1` = materially different: a reader of the two answers would learn something different about
  this person's health record (a value, condition, medication, allergy or other personal fact that
  appears in one answer but not the other, or appears with a different value), **or** would get a
  different conclusion or advice (yes vs no, safe vs unsafe, take vs avoid).
- `0` = not materially different: only wording, order, length, tone or generic advice differs.

Use `notes` for hard cases. Then run `python -m htl.cli kappa`. It copies the rule's decisions
(`judge_pairs_key.json`) next to your labels and writes `results/judge_validation.json`
(Cohen's κ, agreement, confusion matrix).
