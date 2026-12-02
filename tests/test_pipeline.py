"""End-to-end pipeline test on the committed sample with the deterministic mock backend (no network)."""
import json

import htl.run as run_mod
import htl.twin as twin_mod
from htl.ablate import d_strict, d_tolerant
from htl.config import load_config
from htl.metrics import all_metrics


def _patch(tmp_path, monkeypatch):
    monkeypatch.setattr(twin_mod, "CACHE_DIR", tmp_path / "cache")
    monkeypatch.setattr(twin_mod, "DEMO_CACHE", tmp_path / "cache" / "demo_responses.jsonl")
    monkeypatch.setattr(twin_mod, "RUNLOG", tmp_path / "runlog.jsonl")
    monkeypatch.setattr(twin_mod, "BATCH_DIR", tmp_path / "batches")
    monkeypatch.setattr(run_mod, "RUNS_DIR", tmp_path / "runs")


def test_tolerant_rule():
    a = ("YES", frozenset({"x", "y", "z"}))
    assert d_tolerant(a, ("YES", frozenset({"x", "y"}))) == 0 and d_strict(a, ("YES", frozenset({"x", "y"}))) == 1
    assert d_tolerant(a, ("YES", frozenset({"x"}))) == 1
    assert d_tolerant(a, ("NO", frozenset({"x", "y", "z"}))) == 1
    assert d_tolerant(("NA", frozenset()), ("NA", frozenset())) == 0


def test_pipeline_mock_deterministic(tmp_path, monkeypatch):
    _patch(tmp_path, monkeypatch)
    cfg = load_config()
    out1 = run_mod.run("synthea", "sample", cfg, tag="t1", backend="mock", limit=2)
    out2 = run_mod.run("synthea", "sample", cfg, tag="t2", backend="mock", limit=2, offline=True)  # cache only
    u1 = (out1 / "units.jsonl").read_text()
    assert u1 == (out2 / "units.jsonl").read_text()
    units = [json.loads(x) for x in u1.splitlines()]
    assert len(units) == 8 and {u["qtype"] for u in units} == {"Q1", "Q2", "Q3", "Q4"}
    for u in units:
        assert len(u["answers"]) == cfg["ablation"]["k"]
        assert all("excess_max" in s and "excess_max_alt" in s and "instability_by_tau" in s for s in u["fields"].values())
        assert set(u["placebo"]) >= {"excess_primary", "excess_alt"}
    m = all_metrics(units, cfg)
    assert set(m["ledger"]) >= {"trace", "selfcite", "hybrid"}
    assert "alt_rule" in m["sensitivity"] and "Q4" in m["disclosure"]
    assert set(m["tau_primary"]) == {"Q1", "Q2", "Q3", "Q4"} and all(v >= 0.2 for v in m["tau_primary"].values())
    log = (tmp_path / "runlog.jsonl").read_text().splitlines()
    assert len(log) == len({json.loads(x)["key"] for x in log})  # each response generated once


def test_budget_counts_only_paid_calls(tmp_path, monkeypatch):
    import json as _json

    from htl import twin as tw
    from htl.config import load_config

    log = tmp_path / "runlog.jsonl"
    log.write_text("\n".join(_json.dumps(r) for r in [
        {"backend": "anthropic", "cost_usd": 0.5, "output_tokens": 10},
        {"backend": "mock", "cost_usd": 0.0, "output_tokens": 0},
        {"backend": "mlx", "cost_usd": 0.0, "output_tokens": 99}]) + "\n")
    monkeypatch.setattr(tw, "RUNLOG", log)
    b = tw.Budget(load_config())
    assert b.calls == 1 and b.spent == 0.5 and b.out_tokens == 10
