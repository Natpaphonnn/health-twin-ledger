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


def test_truncated_jsonl_last_line_is_skipped_and_appends_stay_readable(tmp_path, monkeypatch, capsys):
    """A force quit mid-write leaves a cut-off last line: loading must warn and skip it, and the next
    append must start on a fresh line so the new row stays readable (resume after a crash)."""
    import json as _json

    from htl import twin as tw
    from htl.config import load_config

    monkeypatch.setattr(tw, "CACHE_DIR", tmp_path)
    monkeypatch.setattr(tw, "DEMO_CACHE", tmp_path / "none.jsonl")
    cache_file = tmp_path / "mock__m.jsonl"
    good = {"key": "k1", "text": "a"}
    cache_file.write_text(_json.dumps(good) + "\n" + '{"key": "k2", "te')  # truncated, no newline
    c = tw.Cache("mock", "m")
    assert set(c.data) == {"k1"}
    assert tw.SKIPPED_LINES[str(cache_file)] == 1
    assert "skipped 1 unreadable line" in capsys.readouterr().err
    c.put({"key": "k2", "text": "b"})  # the lost answer, regenerated on resume
    c2 = tw.Cache("mock", "m")
    assert c2.data["k2"]["text"] == "b" and set(c2.data) == {"k1", "k2"}
    assert tw.SKIPPED_LINES[str(cache_file)] == 1  # the old fragment stays skipped; nothing else breaks

    log = tmp_path / "runlog.jsonl"
    log.write_text(_json.dumps({"backend": "anthropic", "cost_usd": 0.5, "output_tokens": 10}) + "\n"
                   + '{"backend": "anthropic", "cost_')
    monkeypatch.setattr(tw, "RUNLOG", log)
    b = tw.Budget(load_config())
    assert b.calls == 1 and b.spent == 0.5
    tw._log({"backend": "anthropic", "cost_usd": 0.25, "output_tokens": 1})
    b2 = tw.Budget(load_config())
    assert b2.calls == 2 and b2.spent == 0.75


def test_resume_makes_no_duplicate_calls(tmp_path, monkeypatch):
    """Re-running after an interruption only generates answers missing from the cache."""
    from htl import twin as tw
    from htl.config import load_config
    from htl.run import plan, select_persons

    monkeypatch.setattr(tw, "CACHE_DIR", tmp_path)
    monkeypatch.setattr(tw, "DEMO_CACHE", tmp_path / "none.jsonl")
    monkeypatch.setattr(tw, "RUNLOG", tmp_path / "runlog.jsonl")
    cfg = load_config()
    t = tw.Twin(cfg, backend="mock", verbose=False)
    _, reqs = plan(select_persons("synthea", "sample", cfg)[:1], cfg, t)
    uniq = list({r.key: r for r in reqs}.values())
    t.generate_many(uniq[: len(uniq) // 2])  # "crash" half-way
    calls = []
    orig = tw.Twin._mock_generate
    monkeypatch.setattr(tw.Twin, "_mock_generate", lambda self, todo: (calls.append(len(todo)), orig(self, todo)))
    t2 = tw.Twin(cfg, backend="mock", verbose=False)
    t2.generate_many(reqs)
    assert calls == [len(uniq) - len(uniq) // 2]
    t3 = tw.Twin(cfg, backend="mock", verbose=False)
    t3.generate_many(reqs)  # everything cached now: no backend call at all
    assert calls == [len(uniq) - len(uniq) // 2]


def test_second_local_run_on_same_cache_is_refused(tmp_path, monkeypatch):
    """Two concurrent resumes would both generate the same missing answers; the second must stop."""
    import pytest

    pytest.importorskip("mlx_lm")
    from htl import twin as tw
    from htl.config import load_config

    monkeypatch.setattr(tw, "CACHE_DIR", tmp_path)
    monkeypatch.setattr(tw, "DEMO_CACHE", tmp_path / "none.jsonl")
    monkeypatch.setattr(tw, "RUNLOG", tmp_path / "runlog.jsonl")
    a, b = (tw.Twin(load_config(), backend="mlx", verbose=False) for _ in range(2))
    a._mlx = b._mlx = (None, None)  # no model load: nothing to generate
    a._mlx_generate([])
    with pytest.raises(SystemExit, match="already generating"):
        b._mlx_generate([])
