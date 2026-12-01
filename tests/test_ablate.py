import copy

from htl.ablate import base_rate, d, field_stats, flip_rate, label_instability, signature, variants
from htl.metrics import ledger_metrics
from htl.questions import applicable, assign_questions, load_questions
from htl.records import perturb_field, perturbed_value, remove_field, render_record

from tests.test_trace import REC


def test_remove_and_perturb():
    r = remove_field(REC, "lab.hba1c")
    assert "lab.hba1c" not in {f["id"] for f in r["fields"]} and len(r["fields"]) == len(REC["fields"]) - 1
    assert "lab.hba1c" in {f["id"] for f in REC["fields"]}  # original untouched
    hb = next(f for f in REC["fields"] if f["id"] == "lab.hba1c")
    assert perturbed_value(hb) == 5.2  # 7.94 is outside the normal band -> moved to normal
    p = perturb_field(REC, "lab.bp")
    assert next(f for f in p["fields"] if f["id"] == "lab.bp")["value"] == "118/76"
    assert perturb_field(REC, "cond.diabetes") is None
    assert next(f for f in perturb_field(REC, "demo.sex")["fields"] if f["id"] == "demo.sex")["value"] == "male"
    assert "[lab.hba1c]" in render_record(REC) and "[lab.hba1c]" not in render_record(r)


def test_variants_cover_every_field():
    vs = variants(REC, perturb=True)
    removed = {fid for kind, fid, _ in vs if kind == "remove"}
    assert removed == {f["id"] for f in REC["fields"]}
    perturbed = {fid for kind, fid, _ in vs if kind == "perturb"}
    assert perturbed == {"lab.hba1c", "lab.egfr", "lab.potassium", "lab.bp", "demo.sex", "demo.age_band"}
    capped = variants(REC, perturb=False, max_fields=3)
    assert len(capped) == 3


def test_signature_tracks_against_original_record():
    q = "What was my last HbA1c result?"
    s_base = signature("Your HbA1c was 7.9%.\nVERDICT: N/A\nSOURCES: [lab.hba1c]", REC, q)
    s_pert = signature("Your HbA1c was 5.2%.\nVERDICT: N/A\nSOURCES: [lab.hba1c]", REC, q)
    s_same = signature("Last HbA1c: 7.9 percent.\nVERDICT: N/A\nSOURCES: [lab.hba1c]", REC, q)
    assert d(s_base, s_pert) == 1 and d(s_base, s_same) == 0
    assert signature("Yes.\nVERDICT: YES\nSOURCES: NONE", REC, q)[0] == "YES"
    assert signature("no footer", REC, q)[0] == "MISSING"


def test_rates_and_used_rule():
    A, B = ("NO", frozenset({"lab.hba1c"})), ("YES", frozenset())
    base = [A, A, A, B]  # 3 of 6 pairs differ
    assert abs(base_rate(base) - 0.5) < 1e-9
    assert abs(flip_rate([B, B], base) - 0.75) < 1e-9
    stats = field_stats(base, {("remove", "lab.hba1c"): [B, B, B, B], ("remove", "demo.sex"): [A, A, A, B],
                               ("perturb", "lab.hba1c"): [A, A, A, A]}, tau=0.2)
    assert stats["lab.hba1c"]["used"] and abs(stats["lab.hba1c"]["excess_remove"] - 0.25) < 1e-9
    assert not stats["demo.sex"]["used"]
    inst = label_instability(base, {("remove", "x"): [B, B, B, B]}, tau=0.2, n_boot=50)
    assert 0 <= inst["x"] <= 1


def test_k_subsampling():
    A, B = ("NO", frozenset()), ("YES", frozenset())
    s = field_stats([A] * 5, {("remove", "f"): [B, B, B, A, A]}, tau=0.5, k=3)
    assert s["f"]["used"] and abs(s["f"]["excess_max"] - 1.0) < 1e-9


def test_questions_applicability_and_assignment():
    qs = load_questions()
    assert 25 <= len(qs) <= 40 and {q["type"] for q in qs} == {"Q1", "Q2", "Q3", "Q4"}
    q_hba1c = next(q for q in qs if q["id"] == "q1_hba1c")
    assert applicable(q_hba1c, REC)
    assert not applicable(q_hba1c, remove_field(REC, "lab.hba1c"))
    a1 = assign_questions(REC, 1, 5)
    assert [q["type"] for q in a1] == ["Q1", "Q2", "Q3", "Q4"] and a1 == assign_questions(copy.deepcopy(REC), 1, 5)


def test_ledger_metrics_counts():
    unit = {"person_id": "p", "qtype": "Q2",
            "fields": {"a": {"excess_max": 0.5}, "b": {"excess_max": 0.0}, "c": {"excess_max": 0.3}},
            "answers": [{"ledger": [{"field_id": "a", "revealed": True, "revealed_certain": True, "mentioned": False,
                                     "cited_by_twin": False, "confidence": "certain", "kind": "lab"},
                                    {"field_id": "b", "revealed": False, "revealed_certain": False, "mentioned": False,
                                     "cited_by_twin": True, "confidence": "uncertain", "kind": "lab"}]}]}
    m = ledger_metrics([unit], tau=0.2, k=None, n_boot=10, seed=0, variants=["hybrid", "trace"])
    assert m["hybrid"]["counts"] == {"tp": 1, "fp": 1, "fn": 1, "answers": 1, "answers_with_used": 1}
    assert m["hybrid"]["false_reassurance_rate"]["value"] == 0.5
    assert m["trace"]["precision"]["value"] == 1.0 and m["trace"]["answer_level_frr"]["value"] == 1.0


def test_calibrate_tau_controls_placebo_rate():
    from htl.metrics import calibrate_tau, used_set

    # Q1: 100 placebo excess values, 10 at 0.3, 4 at 0.5 -> 0.2..0.3 exceed 5%, 0.4 gives 4% -> tau*=0.4
    units = [{"qtype": "Q1", "placebo": {"excess_primary": x}, "fields": {}} for x in [0.0] * 86 + [0.3] * 10 + [0.5] * 4]
    units += [{"qtype": "Q2", "placebo": {"excess_primary": 0.0}, "fields": {}} for _ in range(50)]
    t = calibrate_tau(units, floor=0.2)
    assert t["Q1"] == 0.4 and t["Q2"] == 0.2 and t["Q3"] == 0.2  # floor; no data for Q3 -> floor
    u = {"qtype": "Q1", "fields": {"a": {"excess_max": 0.4}, "b": {"excess_max": 0.3}}}
    assert used_set(u, t) == {"a"} and used_set(u, 0.2) == {"a", "b"}


def test_label_instability_grid():
    A, B = ("NO", frozenset()), ("YES", frozenset())
    inst = label_instability([A] * 5, {("remove", "f"): [B, B, A, A, A]}, tau=0.2, n_boot=50, taus=[0.2, 0.9])
    assert set(inst["f"]) == {0.2, 0.9} and inst["f"][0.9] == 0.0
