import csv
import json

import pytest

from htl.judge_validation import cohen_kappa, kappa2_report

COLS = ["pair_id", "question", "answer_A", "answer_B", "material_change", "notes"]


def _sheet(path, labels, text="q"):
    with open(path, "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(COLS)
        for i, lab in enumerate(labels, 1):
            w.writerow([i, text, f"a{i}", f"b{i}", lab, ""])


def test_kappa2_report(tmp_path):
    key = {"pairs": [{"pair_id": i, "strict_changed": s, "tolerant_changed": t}
                     for i, (s, t) in enumerate([(1, 1), (1, 0), (0, 0), (1, 1), (0, 0), (1, 0)], 1)]}
    (tmp_path / "key.json").write_text(json.dumps(key))
    _sheet(tmp_path / "l1.csv", [1, 1, 0, 1, 0, 0])
    _sheet(tmp_path / "l2.csv", [1, 0, 0, 1, "?", 1])  # one unusable label
    out = tmp_path / "out.json"
    r = kappa2_report(tmp_path / "l2.csv", tmp_path / "l1.csv", tmp_path / "key.json", out, n_boot=200)
    assert r["n_labelled"] == 5 and r["n_excluded_not_0_or_1"] == 1
    s = r["labeller2_vs_rule"]["strict"]
    assert s["n"] == 5 and s["cohen_kappa"]["value"] == round(cohen_kappa([1, 1, 0, 1, 1], [1, 0, 0, 1, 1]), 4)
    assert s["confusion"] == {"rule1_l2_1": 3, "rule1_l2_0": 1, "rule0_l2_1": 0, "rule0_l2_0": 1}
    hh = r["labeller2_vs_labeller1"]
    assert hh["n"] == 5 and hh["agreement"] == 0.6
    assert "unchanged" in r["primary_rule"] and json.loads(out.read_text())["n_rows"] == 6


def test_kappa2_refuses_different_pairs(tmp_path):
    (tmp_path / "key.json").write_text(json.dumps({"pairs": []}))
    _sheet(tmp_path / "l1.csv", [1, 0])
    _sheet(tmp_path / "l2.csv", [1, 0], text="other question")
    with pytest.raises(SystemExit):
        kappa2_report(tmp_path / "l2.csv", tmp_path / "l1.csv", tmp_path / "key.json", tmp_path / "o.json", n_boot=10)
