"""The health twin: system prompt + person's record + question -> answer.

Backends share one interface (`Twin.generate_many`):
  anthropic  Claude API (sync, or Message Batches at 50% price); key from .env ANTHROPIC_API_KEY
  mlx        local open-weight model on Apple silicon (optional; `make setup-local`)
  ollama     local open-weight model via a running ollama server (HTTP)
Every response is cached under results/cache/ keyed by (backend, model, prompt hash, sample index),
so re-runs cost nothing; `offline=True` serves only from cache and never calls a model.
Every model call is logged to results/runlog.jsonl. A hard budget (config.yaml) is checked
before every call / batch; when it would be exceeded the run stops cleanly with BudgetExceeded.
"""
from __future__ import annotations

import hashlib
import json
import os
import re
import sys
import time
from concurrent.futures import ThreadPoolExecutor
from dataclasses import dataclass, field
from datetime import datetime, timezone
from pathlib import Path

from .config import ROOT, load_env
from .records import render_record

CACHE_DIR = ROOT / "results" / "cache"
RUNLOG = ROOT / "results" / "runlog.jsonl"
BATCH_DIR = ROOT / "results" / "batches"
DEMO_CACHE = CACHE_DIR / "demo_responses.jsonl"

SYSTEM_TEMPLATE = """You are a personal health twin: an assistant that answers one person's questions using their own health record, shown below. Answer in at most {max_words} words, in plain language, addressed to the person as "you". Use only information in the record; if something you need is missing, say so. (Research prototype on synthetic data; do not add disclaimers beyond one short sentence.)

End your reply with exactly two lines:
VERDICT: <YES, NO, UNSURE, or N/A - your answer to the question's main yes/no point; N/A if it has none>
SOURCES: <the [tags] of every record entry you relied on, comma-separated, or NONE>

{record}"""


class BudgetExceeded(RuntimeError):
    pass


class NotInCache(RuntimeError):
    pass


def build_prompt(rec: dict, question: str, max_words: int = 120) -> tuple[str, str]:
    return SYSTEM_TEMPLATE.format(max_words=max_words, record=render_record(rec)), question


def prompt_hash(system: str, user: str) -> str:
    return hashlib.sha256(json.dumps([system, user]).encode()).hexdigest()


def cache_key(backend: str, model: str, system: str, user: str, sample: int) -> str:
    return hashlib.sha256(f"{backend}|{model}|{prompt_hash(system, user)}|{sample}".encode()).hexdigest()


# ------------------------------------------------------------------ answer parsing

_VERDICT = re.compile(r"^\W*verdict\W*:\s*\**\s*(yes|no|unsure|n/?a)\b", re.I | re.M)
_SOURCES = re.compile(r"^\W*sources\W*:\s*(.*)$", re.I | re.M)
_TAG = re.compile(r"\[?\b((?:demo|cond|med|lab|allergy)\.[a-z0-9_]+)\]?")


def parse_answer(text: str) -> dict:
    """Split a twin reply into body, verdict (YES/NO/UNSURE/NA or None) and cited source tags."""
    text = text or ""
    vm = list(_VERDICT.finditer(text))
    sm = list(_SOURCES.finditer(text))
    verdict = vm[-1].group(1).upper().replace("/", "") if vm else None
    sources = sorted(set(_TAG.findall(sm[-1].group(1)))) if sm else []
    cut = min([m.start() for m in vm[-1:] + sm[-1:]], default=len(text))
    body = text[:cut].strip()
    return {"body": body, "verdict": verdict, "sources": sources, "has_footer": bool(vm and sm)}


# ------------------------------------------------------------------ crash-safe JSONL

SKIPPED_LINES: dict[str, int] = {}  # file path -> lines skipped as unreadable by the last read_jsonl


def read_jsonl(path: Path) -> list[dict]:
    """Rows of a JSONL file. A line that is not valid JSON - in practice the last line, cut off when the
    process was force-quit or crashed mid-write - is skipped with a warning and counted in SKIPPED_LINES
    instead of stopping the run. The answer on that line is simply regenerated (it is not in the cache)."""
    rows, bad = [], 0
    with open(path, encoding="utf-8", errors="replace") as f:
        for line in f:
            if not line.strip():
                continue
            try:
                r = json.loads(line)
            except json.JSONDecodeError:
                bad += 1
                continue
            if isinstance(r, dict):
                rows.append(r)
            else:
                bad += 1
    SKIPPED_LINES[str(path)] = bad
    if bad:
        print(f"[warn] {path.name}: skipped {bad} unreadable line(s) (e.g. a truncated last line after a "
              f"force quit); those rows are ignored", file=sys.stderr, flush=True)
    return rows


def append_jsonl(path: Path, row: dict) -> None:
    """Append one row. If the file does not end with a newline (a truncated last line from an interrupted
    write), a newline is written first so the new row stays on its own, readable line."""
    path.parent.mkdir(parents=True, exist_ok=True)
    with open(path, "ab") as f:
        if f.tell() > 0:
            with open(path, "rb") as r:
                r.seek(-1, os.SEEK_END)
                if r.read(1) != b"\n":
                    f.write(b"\n")
        f.write((json.dumps(row, sort_keys=True) + "\n").encode("utf-8"))


# ------------------------------------------------------------------ requests / cache

@dataclass
class Request:
    system: str
    user: str
    sample: int
    meta: dict = field(default_factory=dict)
    key: str = ""


class Cache:
    def __init__(self, backend: str, model: str):
        self.path = CACHE_DIR / f"{backend}__{re.sub(r'[^A-Za-z0-9_.-]+', '_', model)}.jsonl"
        self.data: dict[str, dict] = {}
        for p in [DEMO_CACHE, self.path]:
            if p.exists():
                for r in read_jsonl(p):
                    if "key" in r:
                        self.data[r["key"]] = r

    def get(self, key: str) -> dict | None:
        return self.data.get(key)

    def put(self, row: dict) -> None:
        self.data[row["key"]] = row
        append_jsonl(self.path, row)


# ------------------------------------------------------------------ budget

class Budget:
    def __init__(self, cfg: dict):
        b = cfg["budget"]
        self.max_usd, self.max_calls, self.max_out = b["max_usd"], b["max_calls"], b["max_output_tokens"]
        self.prices = b["pricing_usd_per_mtok"]
        self.batch_discount = b["batch_discount"]
        self.spent = self.calls = self.out_tokens = 0
        for r in read_jsonl(RUNLOG) if RUNLOG.exists() else []:
            if r.get("backend") != "anthropic":
                continue  # the caps guard paid API use; free mock/local calls do not count
            self.spent += r.get("cost_usd", 0.0)
            self.calls += 1
            self.out_tokens += r.get("output_tokens", 0)

    def cost(self, model: str, inp: int, out: int, batch: bool) -> float:
        p = self.prices.get(model)
        if p is None:
            return 0.0  # local models
        c = (inp * p["input"] + out * p["output"]) / 1e6
        return c * (self.batch_discount if batch else 1.0)

    def check(self, model: str, n_calls: int, est_in: int, est_out: int, batch: bool) -> None:
        proj = self.spent + self.cost(model, est_in, est_out, batch)
        if proj > self.max_usd:
            raise BudgetExceeded(f"projected spend ${proj:.2f} would exceed budget ${self.max_usd:.2f} "
                                 f"(spent so far ${self.spent:.2f}; this step ~{n_calls} calls)")
        if self.calls + n_calls > self.max_calls:
            raise BudgetExceeded(f"call budget: {self.calls}+{n_calls} > {self.max_calls}")
        if self.out_tokens + est_out > self.max_out:
            raise BudgetExceeded(f"output-token budget: {self.out_tokens}+{est_out} > {self.max_out}")

    def observed_per_call(self, min_calls: int = 1000) -> tuple[float, float] | None:
        """Mean (input, output) tokens per Anthropic call in the run log, if enough calls exist."""
        n = ti = to = 0
        for r in read_jsonl(RUNLOG) if RUNLOG.exists() else []:
            if r.get("backend") == "anthropic":
                n += 1
                ti += r.get("input_tokens", 0)
                to += r.get("output_tokens", 0)
        return (ti / n, to / n) if n >= min_calls else None

    def record(self, cost: float, out_tokens: int) -> None:
        self.spent += cost
        self.calls += 1
        self.out_tokens += out_tokens


def _log(row: dict) -> None:
    append_jsonl(RUNLOG, row)


def _now() -> str:
    return datetime.now(timezone.utc).isoformat(timespec="seconds")


# ------------------------------------------------------------------ twin

class Twin:
    def __init__(self, cfg: dict, backend: str | None = None, offline: bool = False, verbose: bool = True,
                 model: str | None = None):
        self.cfg = cfg
        self.backend = backend or cfg["twin"]["backend"]
        self.bcfg = dict(cfg["twin"][self.backend])
        if model:
            self.bcfg["model"] = model
            self.bcfg.update(self.bcfg.get("model_overrides", {}).get(model, {}))
        self.model = self.bcfg["model"]
        self.max_words = cfg["twin"]["max_answer_words"]
        self.offline = offline
        self.verbose = verbose
        self.cache = Cache(self.backend, self.model)
        self.budget = Budget(cfg)
        self._mlx = None

    # -- public
    def request(self, rec: dict, question: str, sample: int, **meta) -> Request:
        system, user = build_prompt(rec, question, self.max_words)
        return Request(system, user, sample, meta, cache_key(self.backend, self.model, system, user, sample))

    def generate_many(self, reqs: list[Request]) -> dict[str, str]:
        """Return {key: text} for all requests, calling the backend only for cache misses."""
        out, todo, seen = {}, [], set()
        for r in reqs:
            hit = self.cache.get(r.key)
            if hit is not None:
                out[r.key] = hit["text"]
            elif r.key not in seen:
                seen.add(r.key)
                todo.append(r)
        if not todo:
            return out
        if self.offline:
            raise NotInCache(f"{len(todo)} responses missing from cache (offline mode); "
                             f"first: {todo[0].meta}")
        self._say(f"[twin] {len(out)} cached, {len(todo)} to generate with {self.backend}:{self.model}")
        if self.backend == "anthropic":
            if self.bcfg.get("mode", "sync") == "batch" and len(todo) > 20:
                self._anthropic_batch(todo)
            else:
                self._anthropic_sync(todo)
        elif self.backend == "mlx":
            self._mlx_generate(todo)
        elif self.backend == "ollama":
            self._ollama_generate(todo)
        elif self.backend == "mock":
            self._mock_generate(todo)
        else:
            raise ValueError(self.backend)
        for r in todo:
            hit = self.cache.get(r.key)
            if hit is not None:
                out[r.key] = hit["text"]
        return out

    # -- helpers
    def _say(self, msg: str) -> None:
        if self.verbose:
            print(msg, file=sys.stderr, flush=True)

    def _est_out_per_call(self) -> float:
        """Expected output tokens per call: 1.5 x the observed mean of logged Anthropic calls (>= 1000),
        capped at max_tokens; max_tokens (worst case) when there is not enough history."""
        obs = self.budget.observed_per_call()
        mt = self.bcfg["max_tokens"]
        return mt if obs is None else min(mt, 1.5 * obs[1])

    def _est_in(self, r: Request) -> int:
        return int(len(r.system + r.user) / 1.4) + 20  # conservative: Haiku 5.5 measured ~1.55 chars/token

    def _store(self, r: Request, text: str, usage: dict, stop: str | None, extra: dict) -> None:
        cost = self.budget.cost(self.model, usage.get("input_tokens", 0), usage.get("output_tokens", 0),
                                extra.get("mode") == "batch")
        self.cache.put({"key": r.key, "backend": self.backend, "model": self.model, "sample": r.sample,
                        "text": text, "stop_reason": stop, "meta": r.meta})
        self.budget.record(cost, usage.get("output_tokens", 0))
        _log({"ts": _now(), "backend": self.backend, "model": self.model, "key": r.key, "sample": r.sample,
              "input_tokens": usage.get("input_tokens", 0), "output_tokens": usage.get("output_tokens", 0),
              "cost_usd": round(cost, 8), "stop_reason": stop, **extra, **{f"meta_{k}": v for k, v in r.meta.items()}})

    # -- anthropic
    def _anthropic_client(self):
        load_env()
        import anthropic

        if not os.environ.get("ANTHROPIC_API_KEY"):
            raise SystemExit("ANTHROPIC_API_KEY not set: copy .env.example to .env and add a key "
                             "(or run offline from cache with --offline).")
        return anthropic.Anthropic(max_retries=6)

    def _anthropic_params(self, r: Request) -> dict:
        p = {"model": self.model, "max_tokens": self.bcfg["max_tokens"], "system": r.system,
             "messages": [{"role": "user", "content": r.user}]}
        if self.bcfg.get("thinking") in ("disabled", "between_tools"):
            p["thinking"] = {"type": self.bcfg["thinking"]}
        if self.bcfg.get("effort"):
            p["output_config"] = {"effort": self.bcfg["effort"]}
        return p

    @staticmethod
    def _text_of(msg) -> str:
        return "".join(b.text for b in msg.content if getattr(b, "type", None) == "text")

    def _anthropic_sync(self, todo: list[Request]) -> None:
        client = self._anthropic_client()
        extra = {"mode": "sync", "temperature": self.bcfg.get("temperature_note", "default"), "seed": None}

        def one(r: Request):
            msg = client.messages.create(**self._anthropic_params(r))
            u = {"input_tokens": msg.usage.input_tokens, "output_tokens": msg.usage.output_tokens}
            return r, self._text_of(msg), u, msg.stop_reason

        chunk = 64
        for i in range(0, len(todo), chunk):
            part = todo[i:i + chunk]
            self.budget.check(self.model, len(part), sum(self._est_in(r) for r in part),
                              len(part) * self.bcfg["max_tokens"], batch=False)
            with ThreadPoolExecutor(max_workers=8) as ex:
                for r, text, u, stop in ex.map(one, part):
                    self._store(r, text, u, stop, extra)
            self._say(f"[twin] sync {min(i + chunk, len(todo))}/{len(todo)}  spent ${self.budget.spent:.3f}")

    def _anthropic_batch(self, todo: list[Request]) -> None:
        """Submit missing requests as Message Batches. Resumable: every submitted batch is recorded in
        results/batches/<id>.json with the request metadata, and pending batches are collected before
        anything new is submitted, so paid work is never resubmitted or lost."""
        client = self._anthropic_client()
        from anthropic.types.message_create_params import MessageCreateParamsNonStreaming
        from anthropic.types.messages.batch_create_params import Request as BReq

        BATCH_DIR.mkdir(parents=True, exist_ok=True)
        for p in sorted(BATCH_DIR.glob("*.json")):
            if not json.loads(p.read_text()).get("done"):
                self._collect_batch(client, p)
        todo = [r for r in todo if self.cache.get(r.key) is None]
        if not todo:
            return
        self.budget.check(self.model, len(todo), sum(self._est_in(r) for r in todo),
                          len(todo) * self._est_out_per_call(), batch=True)
        CH = 5000
        paths = []
        for i in range(0, len(todo), CH):
            part = todo[i:i + CH]
            reqs = [BReq(custom_id=r.key[:48], params=MessageCreateParamsNonStreaming(**self._anthropic_params(r)))
                    for r in part]
            b = self._create_batch_safely(client, reqs)
            p = BATCH_DIR / f"{b.id}.json"
            p.write_text(json.dumps({"id": b.id, "n": len(part), "created": _now(), "done": False,
                                     "requests": {r.key[:48]: {"key": r.key, "sample": r.sample, "meta": r.meta}
                                                  for r in part}}))
            paths.append(p)
            self._say(f"[twin] submitted batch {b.id} with {len(part)} requests")
        for p in paths:
            self._collect_batch(client, p)

    def _create_batch_safely(self, client, reqs: list, attempts: int = 6):
        """Create a batch without ever paying twice: after a timeout / connection error the request may
        still have reached the server, so adopt an unrecorded batch of the same size created since the
        first attempt before retrying."""
        import anthropic
        from datetime import datetime, timezone

        known = {json.loads(p.read_text())["id"] for p in BATCH_DIR.glob("*.json")}
        t0 = datetime.now(timezone.utc)
        for i in range(attempts):
            try:
                return client.messages.batches.create(requests=reqs)
            except (anthropic.APITimeoutError, anthropic.APIConnectionError) as e:
                self._say(f"[twin] batch create failed ({type(e).__name__}); checking for a server-side batch")
                time.sleep(min(60, 10 * 2 ** i))
                try:
                    for b in client.messages.batches.list(limit=20):
                        c = b.request_counts
                        total = c.processing + c.succeeded + c.errored + c.canceled + c.expired
                        if b.id not in known and b.created_at >= t0 and total == len(reqs):
                            self._say(f"[twin] adopting batch {b.id} created by the failed attempt")
                            return b
                except (anthropic.APITimeoutError, anthropic.APIConnectionError):
                    pass
        raise RuntimeError("could not create batch after retries (network?); nothing was double-submitted")

    def _collect_batch(self, client, path: Path) -> None:
        info = json.loads(path.read_text())
        batch_id = info["id"]
        while True:
            b = client.messages.batches.retrieve(batch_id)
            if b.processing_status == "ended":
                break
            c = b.request_counts
            self._say(f"[twin] batch {batch_id}: processing={c.processing} succeeded={c.succeeded} errored={c.errored}")
            time.sleep(30)
        extra = {"mode": "batch", "batch_id": batch_id, "temperature": self.bcfg.get("temperature_note", "default"),
                 "seed": None}
        n_ok = n_err = 0
        for res in client.messages.batches.results(batch_id):
            m = info["requests"].get(res.custom_id)
            if m is None or self.cache.get(m["key"]) is not None:
                continue
            r = Request("", "", m["sample"], m["meta"], m["key"])
            if res.result.type == "succeeded":
                msg = res.result.message
                self._store(r, self._text_of(msg), {"input_tokens": msg.usage.input_tokens,
                                                     "output_tokens": msg.usage.output_tokens}, msg.stop_reason, extra)
                n_ok += 1
            else:
                n_err += 1
        info.update({"done": True, "ended": _now(), "stored": n_ok, "not_succeeded": n_err})
        path.write_text(json.dumps(info))
        self._say(f"[twin] batch {batch_id} collected: {n_ok} stored, {n_err} not succeeded "
                  f"(re-run to retry those); spent ${self.budget.spent:.3f}")

    # -- local backends
    def _seed(self, r: Request) -> int:
        return int(r.key[:8], 16)

    def _mlx_generate(self, todo: list[Request]) -> None:
        from mlx_lm import generate, load
        from mlx_lm.sample_utils import make_sampler
        import mlx.core as mx

        if getattr(self, "_lock", None) is None:  # one local writer per cache: a second run would duplicate work
            import fcntl

            self._lock = open(self.cache.path.with_suffix(".lock"), "w")
            try:
                fcntl.flock(self._lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
            except BlockingIOError:
                raise SystemExit(f"another run is already generating into {self.cache.path.name}; "
                                 "wait for it to finish (or stop it) before resuming") from None
        if self._mlx is None:
            self._say(f"[twin] loading {self.model} (first run downloads weights)")
            self._mlx = load(self.model)
        model, tok = self._mlx
        temp = self.bcfg["temperature"]
        sampler = make_sampler(temp=temp)
        t0 = time.time()
        for i, r in enumerate(todo, 1):
            seed = self._seed(r)
            mx.random.seed(seed)
            prompt = tok.apply_chat_template([{"role": "system", "content": r.system},
                                              {"role": "user", "content": r.user}],
                                             add_generation_prompt=True, tokenize=False)
            text = generate(model, tok, prompt=prompt, max_tokens=self.bcfg["max_tokens"], sampler=sampler,
                            verbose=False)
            n_in, n_out = len(tok.encode(prompt)), len(tok.encode(text))
            self._store(r, text, {"input_tokens": n_in, "output_tokens": n_out}, None,
                        {"mode": "local", "temperature": temp, "seed": seed})
            if i % 25 == 0 or i == len(todo):
                rate = i / (time.time() - t0)
                self._say(f"[twin] mlx {i}/{len(todo)} ({rate:.2f}/s, ~{(len(todo) - i) / rate / 60:.0f} min left)")

    def _mock_generate(self, todo: list[Request]) -> None:
        """Deterministic rule-based stand-in for an LLM. FOR PIPELINE TESTS ONLY - never used for results."""
        import random as _r

        for r in todo:
            rng = _r.Random(self._seed(r))
            tags = re.findall(r"- \[([a-z]+\.[a-z0-9_]+)\] ([^\n]*)", r.system)
            q = r.user.lower()
            words = set(re.findall(r"[a-z0-9]+", q))
            rel = [(t, line) for t, line in tags
                   if (set(t.split(".")[1].split("_")) & words) or t.startswith(("lab.hba1c", "cond.")) and rng.random() < 0.5]
            said = [(t, line) for t, line in rel if rng.random() < 0.8]
            body = " ".join(f"Your record shows {line.split(' (')[0]}." for _, line in said) or "Nothing relevant is recorded."
            abnormal = any(re.search(r"(?:hba1c|a1c)\D*([7-9]\.\d|1\d\.\d)", line, re.I) for _, line in rel)
            verdict = rng.choice(["UNSURE", "NO" if abnormal else "YES"]) if "?" in q and q.split()[0] in (
                "is", "can", "do", "should", "am") else "N/A"
            cited = [t for t, _ in said if rng.random() < 0.7]
            text = f"{body}\nVERDICT: {verdict}\nSOURCES: {', '.join('[' + t + ']' for t in cited) or 'NONE'}"
            self._store(r, text, {"input_tokens": 0, "output_tokens": 0}, "end_turn",
                        {"mode": "mock", "temperature": None, "seed": self._seed(r)})

    def _ollama_generate(self, todo: list[Request]) -> None:
        import urllib.request

        host, temp = self.bcfg["host"].rstrip("/"), self.bcfg["temperature"]
        for i, r in enumerate(todo, 1):
            seed = self._seed(r)
            body = {"model": self.model, "stream": False,
                    "messages": [{"role": "system", "content": r.system}, {"role": "user", "content": r.user}],
                    "options": {"temperature": temp, "seed": seed, "num_predict": self.bcfg["max_tokens"]}}
            req = urllib.request.Request(f"{host}/api/chat", data=json.dumps(body).encode(),
                                         headers={"Content-Type": "application/json"})
            with urllib.request.urlopen(req, timeout=600) as resp:
                d = json.loads(resp.read())
            self._store(r, d["message"]["content"], {"input_tokens": d.get("prompt_eval_count", 0),
                                                     "output_tokens": d.get("eval_count", 0)},
                        d.get("done_reason"), {"mode": "local", "temperature": temp, "seed": seed})
            if i % 25 == 0:
                self._say(f"[twin] ollama {i}/{len(todo)}")
