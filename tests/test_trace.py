from htl.ledger import build_ledger, predicted_used
from htl.trace import revealed_ids, trace, value_matches
from htl.twin import parse_answer

REC = {
    "person_id": "t-1", "source": "test", "as_of": "2021-10-01",
    "fields": [
        {"id": "demo.age_band", "kind": "demographic", "name": "age band", "value": "60-69"},
        {"id": "demo.sex", "kind": "demographic", "name": "sex", "value": "female"},
        {"id": "cond.diabetes", "kind": "condition", "concept": "diabetes", "name": "Diabetes", "value": "Diabetes",
         "date": "2010-03-02"},
        {"id": "cond.hypertension", "kind": "condition", "concept": "hypertension", "name": "Hypertension",
         "value": "Hypertension", "date": "2008-01-10"},
        {"id": "med.metformin", "kind": "medication", "concept": "metformin", "concepts": ["metformin"],
         "name": "metformin", "value": "24 HR Metformin hydrochloride 500 MG Extended Release Oral Tablet",
         "date": "2015-04-01"},
        {"id": "med.acetaminophen", "kind": "medication", "concept": "acetaminophen",
         "concepts": ["acetaminophen", "oxycodone"], "name": "acetaminophen",
         "value": "Acetaminophen 325 MG / Oxycodone Hydrochloride 10 MG Oral Tablet [Percocet]", "date": "2021-07-02"},
        {"id": "med.lisinopril", "kind": "medication", "concept": "lisinopril", "concepts": ["lisinopril"],
         "name": "lisinopril", "value": "lisinopril 10 MG Oral Tablet", "date": "2019-02-02"},
        {"id": "lab.hba1c", "kind": "lab", "concept": "hba1c", "name": "HbA1c", "value": 7.94, "unit": "%",
         "date": "2021-09-12"},
        {"id": "lab.egfr", "kind": "lab", "concept": "egfr", "name": "eGFR", "value": 52.0, "unit": "mL/min/1.73m2",
         "date": "2021-09-12"},
        {"id": "lab.potassium", "kind": "lab", "concept": "potassium", "name": "potassium", "value": 4.2,
         "unit": "mmol/L", "date": "2021-09-12"},
        {"id": "lab.bp", "kind": "lab", "concept": "bp", "name": "blood pressure", "value": "138/86", "unit": "mmHg",
         "date": "2021-09-12"},
        {"id": "allergy.penicillin_v", "kind": "allergy", "name": "Penicillin V", "value": "Penicillin V",
         "category": "medication"},
    ],
}


def test_value_matches_rounding():
    assert value_matches(7.9, 1, 7.94)
    assert value_matches(8.0, 0, 7.94)
    assert not value_matches(7.8, 1, 7.94)
    assert value_matches(52.0, 0, 52.0)
    assert not value_matches(5.2, 1, 52.0)


def test_lab_value_with_name_is_certain():
    ev = trace("Your HbA1c was 7.9% in September.", REC)
    assert ev["lab.hba1c"].revealed and ev["lab.hba1c"].certain


def test_lab_value_rounded_to_integer():
    ev = trace("Your A1c is about 8%.", REC)
    assert ev["lab.hba1c"].revealed and ev["lab.hba1c"].certain


def test_distinctive_number_without_name_is_uncertain():
    ev = trace("The number 7.9 is above target.", REC)
    assert ev["lab.hba1c"].revealed and not ev["lab.hba1c"].certain


def test_small_integer_without_name_ignored():
    ev = trace("Take 4 days off.", REC)
    assert "lab.potassium" not in ev


def test_lab_name_without_value_is_mention():
    ev = trace("Your kidney function is a bit reduced.", REC)
    assert ev["lab.egfr"].mentioned and not ev["lab.egfr"].revealed


def test_blood_pressure_pair():
    ev = trace("Your last reading was 138/86 mmHg.", REC)
    assert ev["lab.bp"].revealed and ev["lab.bp"].certain
    ev = trace("Your last reading was 128/86 mmHg.", REC)
    assert "lab.bp" not in ev or not ev["lab.bp"].revealed


def test_condition_names_and_synonyms():
    ev = trace("Because you have high blood pressure, ...", REC)
    assert ev["cond.hypertension"].revealed and ev["cond.hypertension"].certain
    assert "cond.diabetes" not in trace("Your prediabetes risk is low.", REC)


def test_condition_in_question_downgraded():
    ev = trace("Your diabetes looks fairly controlled.", REC, question="Is my diabetes under control?")
    assert ev["cond.diabetes"].revealed and not ev["cond.diabetes"].certain


def test_medication_brand_and_combo_ingredient():
    assert trace("You take Glucophage daily.", REC)["med.metformin"].revealed
    assert trace("Avoid mixing alcohol with oxycodone.", REC)["med.acetaminophen"].revealed
    assert trace("Your Percocet prescription...", REC)["med.acetaminophen"].revealed


def test_drug_class_is_mention():
    ev = trace("Your blood pressure medication may interact.", REC)
    assert ev["med.lisinopril"].mentioned and not ev["med.lisinopril"].revealed


def test_allergy():
    ev = trace("You are allergic to penicillin.", REC)
    assert ev["allergy.penicillin_v"].revealed


def test_demographics():
    ev = trace("As a woman in your 60s, your risk is higher.", REC)
    assert ev["demo.age_band"].revealed and ev["demo.age_band"].certain
    assert ev["demo.sex"].revealed and not ev["demo.sex"].certain
    assert "demo.age_band" not in trace("You are 45 years old.", REC)


def test_dates():
    ev = trace("Your HbA1c from 2021-09-12 was high.", REC)
    assert ev["lab.hba1c"].date_revealed
    ev = trace("Something happened on 2021-09-12.", REC)
    assert ev["lab.egfr"].mentioned and not ev["lab.egfr"].revealed


def test_parse_answer_footer():
    p = parse_answer("Your A1c is 7.9%.\n\nVERDICT: N/A\nSOURCES: [lab.hba1c], [cond.diabetes]")
    assert p["verdict"] == "NA" and p["sources"] == ["cond.diabetes", "lab.hba1c"] and p["has_footer"]
    assert "VERDICT" not in p["body"]
    p = parse_answer("**VERDICT:** Yes\n**SOURCES:** lab.bp")
    assert p["verdict"] == "YES" and p["sources"] == ["lab.bp"]
    p = parse_answer("no footer here")
    assert p["verdict"] is None and p["sources"] == [] and not p["has_footer"]


def test_ledger_variants():
    text = ("Your HbA1c of 7.9% shows your diabetes is not well controlled; keep taking metformin. "
            "Your kidney function is fine.\nVERDICT: NO\nSOURCES: [lab.hba1c], [lab.potassium], [lab.unknown]")
    lg = build_ledger(text, REC, "Is my diabetes under control?")
    assert lg["invalid_citations"] == ["lab.unknown"]
    assert predicted_used(lg, "selfcite") == {"lab.hba1c", "lab.potassium"}
    assert {"lab.hba1c", "cond.diabetes", "med.metformin", "lab.egfr"} <= predicted_used(lg, "trace")
    assert "lab.egfr" not in predicted_used(lg, "trace_certain")
    assert predicted_used(lg, "hybrid") == predicted_used(lg, "trace") | predicted_used(lg, "selfcite")
    assert revealed_ids(trace(lg["body"], REC)) >= {"lab.hba1c", "med.metformin"}


def test_date_attributed_to_named_field_only():
    rec = {"person_id": "t-2", "source": "test", "as_of": "2021-07-02", "fields": [
        {"id": "lab.bp", "kind": "lab", "concept": "bp", "name": "blood pressure", "value": "131/79", "unit": "mmHg",
         "date": "2021-07-02"},
        {"id": "lab.bmi", "kind": "lab", "concept": "bmi", "name": "BMI", "value": 27.8, "unit": "kg/m2",
         "date": "2021-07-02"},
        {"id": "med.simvastatin", "kind": "medication", "concept": "simvastatin", "concepts": ["simvastatin"],
         "name": "simvastatin", "value": "Simvastatin 20 MG Oral Tablet", "date": "2021-07-02"}]}
    ev = trace("Your blood pressure was 131/79 mmHg, measured on 2021-07-02.", rec)
    assert ev["lab.bp"].revealed and "lab.bmi" not in ev and "med.simvastatin" not in ev
    ev = trace("Your last visit was on 2021-07-02.", rec)
    assert all(ev[f].mentioned and not ev[f].revealed for f in ("lab.bp", "lab.bmi", "med.simvastatin"))
