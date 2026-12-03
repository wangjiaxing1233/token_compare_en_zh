"""Runs the Chinese/English token experiment.

Each call = one system prompt + one user message, no tools, no history. Every call appends one line to a
JSONL file, including the raw provider response, so metrics can be recomputed without calling the APIs again.

Examples
  python run_experiment.py --mode pilot --dry-run          # no API calls, fake responses, checks the pipeline
  python run_experiment.py --mode pilot                    # 5 tasks x 4 conditions x 4 models x 3 repeats = 240 calls
  python run_experiment.py --mode pilot --models M1        # one model only
  python run_experiment.py --mode full                     # 68 x 4 x 4 x 3 = 3,264 calls
The run can be interrupted and restarted: finished calls are skipped.
"""
import argparse, json, os, random, re, sys, threading, time
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timezone

import requests

HERE = os.path.dirname(os.path.abspath(__file__))
CLIENT = f"raw HTTP via requests {requests.__version__}"


# ------------------------------------------------------------------ request builders
def build_request(m, system, user):
    """Returns (headers, body). The body is saved with every result; headers (which hold the key) are not."""
    key = os.environ.get(m["api_key_env"], "")
    p = m["provider"]
    if p == "anthropic":
        body = {"model": m["model_id"], "max_tokens": m["max_output_tokens"], "system": system,
                "messages": [{"role": "user", "content": user}], **m.get("extra_body", {})}
        return {"x-api-key": key, "anthropic-version": "2023-06-01", "content-type": "application/json"}, body
    if p == "openai_responses":
        body = {"model": m["model_id"], "instructions": system, "input": [{"role": "user", "content": user}],
                "max_output_tokens": m["max_output_tokens"], **m.get("extra_body", {})}
        return {"Authorization": f"Bearer {key}", "content-type": "application/json"}, body
    if p == "gemini":
        body = {"system_instruction": {"parts": [{"text": system}]},
                "contents": [{"role": "user", "parts": [{"text": user}]}],
                "generationConfig": {"maxOutputTokens": m["max_output_tokens"], **m.get("extra_generation_config", {})}}
        return {"x-goog-api-key": key, "content-type": "application/json"}, body
    if p == "openai_chat":
        body = {"model": m["model_id"], "messages": [{"role": "system", "content": system}, {"role": "user", "content": user}],
                "max_tokens": m["max_output_tokens"], **m.get("extra_body", {})}
        return {"Authorization": f"Bearer {key}", "content-type": "application/json"}, body
    raise ValueError(p)


# ------------------------------------------------------------------ response parsers (usage mapping rules)
def _find_count(d, words):
    """First numeric value in a nested usage dict whose key contains one of the words; None if absent."""
    if isinstance(d, dict):
        for k, v in d.items():
            if any(w in k.lower() for w in words) and isinstance(v, (int, float)) and not isinstance(v, bool):
                return int(v)
        for v in d.values():
            r = _find_count(v, words)
            if r is not None:
                return r
    return None


def parse_response(provider, r):
    """Maps one provider response to the common fields. Missing counts stay None (never 0)."""
    if provider == "anthropic":
        u = r.get("usage", {})
        cached = u.get("cache_read_input_tokens")
        inp = u.get("input_tokens", 0) + (u.get("cache_creation_input_tokens") or 0) + (cached or 0)
        text = "".join(b.get("text", "") for b in r.get("content", []) if b.get("type") == "text")
        return dict(text=text, input_tokens=inp, output_tokens_billed=u.get("output_tokens"), cached_input_tokens=cached,
                    reasoning_tokens=_find_count(u, ("thinking", "reasoning")), raw_usage=u,
                    stop_reason=r.get("stop_reason"), truncated=r.get("stop_reason") == "max_tokens", model_id_returned=r.get("model"))
    if provider == "openai_responses":
        u = r.get("usage", {})
        text = "".join(c.get("text", "") for item in r.get("output", []) if item.get("type") == "message"
                       for c in item.get("content", []) if c.get("type") == "output_text")
        reason = (r.get("incomplete_details") or {}).get("reason")
        return dict(text=text, input_tokens=u.get("input_tokens"), output_tokens_billed=u.get("output_tokens"),
                    cached_input_tokens=(u.get("input_tokens_details") or {}).get("cached_tokens"),
                    reasoning_tokens=(u.get("output_tokens_details") or {}).get("reasoning_tokens"), raw_usage=u,
                    stop_reason=reason or r.get("status"), truncated=reason == "max_output_tokens", model_id_returned=r.get("model"))
    if provider == "gemini":
        u = r.get("usageMetadata", {})
        cand = (r.get("candidates") or [{}])[0]
        text = "".join(p.get("text", "") for p in (cand.get("content") or {}).get("parts", []) if not p.get("thought"))
        thoughts, visible = u.get("thoughtsTokenCount"), u.get("candidatesTokenCount")
        billed = None if visible is None else visible + (thoughts or 0)
        return dict(text=text, input_tokens=u.get("promptTokenCount"), output_tokens_billed=billed,
                    cached_input_tokens=u.get("cachedContentTokenCount"), reasoning_tokens=thoughts, raw_usage=u,
                    stop_reason=cand.get("finishReason"), truncated=cand.get("finishReason") == "MAX_TOKENS",
                    model_id_returned=r.get("modelVersion"))
    if provider == "openai_chat":
        u = r.get("usage", {})
        ch = (r.get("choices") or [{}])[0]
        return dict(text=(ch.get("message") or {}).get("content") or "", input_tokens=u.get("prompt_tokens"),
                    output_tokens_billed=u.get("completion_tokens"),
                    cached_input_tokens=(u.get("prompt_tokens_details") or {}).get("cached_tokens"),
                    reasoning_tokens=(u.get("completion_tokens_details") or {}).get("reasoning_tokens"), raw_usage=u,
                    stop_reason=ch.get("finish_reason"), truncated=ch.get("finish_reason") == "length", model_id_returned=r.get("model"))
    raise ValueError(provider)


# ------------------------------------------------------------------ answer-language check
CODE_FENCE = re.compile(r"```.*?```", re.S)


def detect_language(text):
    """Language of the prose outside code fences: 'zh' if at least 20% of its letters are CJK, else 'en';
    'none' if there is almost no prose. Chinese answers keep many English technical terms, hence the low threshold."""
    prose = re.sub(r"`[^`\n]*`", " ", CODE_FENCE.sub(" ", text))
    cjk = len(re.findall(r"[一-鿿]", prose))
    latin = len(re.findall(r"[A-Za-z]", prose))
    if 2 * cjk + latin < 20:  # a CJK character carries roughly as much as two Latin letters
        return "none"
    return "zh" if cjk / (cjk + latin) >= 0.2 else "en"


# ------------------------------------------------------------------ dry-run: fake provider-shaped responses
def fake_response(provider, model_id, user, answer_lang, rnd):
    text = ("这是一个示例回答，用于检查流程是否正常。" if answer_lang == "zh" else "This is a sample answer used to check the pipeline works.") \
           + "\n\n```python\ndef f():\n    return 1\n```"
    i, o, t = len(user) // 3 + 20, rnd.randint(80, 400), rnd.randint(50, 200)
    if provider == "anthropic":
        return {"model": model_id, "stop_reason": "end_turn", "content": [{"type": "text", "text": text}],
                "usage": {"input_tokens": i, "output_tokens": o, "cache_read_input_tokens": 0, "cache_creation_input_tokens": 0}}
    if provider == "openai_responses":
        return {"model": model_id, "status": "completed", "output": [{"type": "message", "content": [{"type": "output_text", "text": text}]}],
                "usage": {"input_tokens": i, "output_tokens": o, "input_tokens_details": {"cached_tokens": 0}, "output_tokens_details": {"reasoning_tokens": 0}}}
    if provider == "gemini":
        return {"modelVersion": model_id, "candidates": [{"finishReason": "STOP", "content": {"parts": [{"text": text}]}}],
                "usageMetadata": {"promptTokenCount": i, "candidatesTokenCount": o, "thoughtsTokenCount": t, "totalTokenCount": i + o + t}}
    return {"model": model_id, "choices": [{"finish_reason": "stop", "message": {"content": text}}],
            "usage": {"prompt_tokens": i, "completion_tokens": o, "completion_tokens_details": {"reasoning_tokens": 0}}}


# ------------------------------------------------------------------ one call
RETRY_STATUS = {408, 409, 429, 500, 502, 503, 504, 529}


def call_api(m, headers, body, max_retries=8):
    """POST with retries on network errors and retryable statuses. Returns (json, retries). Other errors raise."""
    for attempt in range(max_retries + 1):
        try:
            resp = requests.post(m["url"], headers=headers, json=body, timeout=900)
            if resp.status_code == 200:
                return resp.json(), attempt
            if resp.status_code not in RETRY_STATUS:
                raise RuntimeError(f"HTTP {resp.status_code}: {resp.text[:500]}")
            err = f"HTTP {resp.status_code}"
        except requests.RequestException as e:
            err = repr(e)
        if attempt == max_retries:
            raise RuntimeError(f"gave up after {max_retries} retries: {err}")
        time.sleep(min(120, 2 ** attempt + random.random()))


def run_job(job, cfg, dry_run):
    m = cfg["models"][job["model"]]
    cond = cfg["conditions"][job["condition"]]
    system = cfg["system_prompt"][cond["answer"]]
    user = job["task"]["prompt_" + cond["prompt"]]
    headers, body = build_request(m, system, user)
    t0 = time.time()
    if dry_run:
        raw, retries = fake_response(m["provider"], m["model_id"], user, cond["answer"], random.Random(job["run_id"])), 0
    else:
        raw, retries = call_api(m, headers, body)
    p = parse_response(m["provider"], raw)
    lang = detect_language(p["text"])
    billed, reasoning = p["output_tokens_billed"], p["reasoning_tokens"]
    return {
        "run_id": job["run_id"], "mode": job["mode"], "dry_run": dry_run,
        "task_id": job["task"]["task_id"], "category": job["task"]["category"], "condition": job["condition"],
        "prompt_lang": cond["prompt"], "answer_lang": cond["answer"],
        "model": job["model"], "model_id_requested": m["model_id"], "model_id_returned": p["model_id_returned"],
        "reasoning_setting": m["reasoning_setting"], "repeat": job["repeat"],
        "input_tokens": p["input_tokens"], "output_tokens_billed": billed, "reasoning_tokens": reasoning,
        "visible_output_tokens": None if (billed is None or reasoning is None) else billed - reasoning,
        "cached_input_tokens": p["cached_input_tokens"], "raw_usage": p["raw_usage"],
        "stop_reason": p["stop_reason"], "truncated": bool(p["truncated"]),
        "answer_language": lang, "language_ok": None if lang == "none" else lang == cond["answer"],
        "output_text": p["text"], "raw_response": raw,
        "request_params": body, "client": CLIENT, "region": m["region"], "retries": retries,
        "timestamp": datetime.now(timezone.utc).isoformat(timespec="seconds"), "latency_s": round(time.time() - t0, 3),
    }


# ------------------------------------------------------------------ main
def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--mode", choices=["pilot", "full"], required=True)
    ap.add_argument("--models", nargs="*", help="subset such as M1 M3; default all")
    ap.add_argument("--repeats", type=int, help="override config (use 5 only if the pilot rule says so)")
    ap.add_argument("--dry-run", action="store_true", help="no API calls; fake responses")
    ap.add_argument("--workers", type=int, default=4)
    ap.add_argument("--tasks", default=os.path.join(HERE, "data", "tasks.json"))
    ap.add_argument("--config", default=os.path.join(HERE, "config.json"))
    ap.add_argument("--out")
    a = ap.parse_args()

    cfg = json.load(open(a.config, encoding="utf-8"))
    tasks = json.load(open(a.tasks, encoding="utf-8"))["tasks"]
    seed, repeats = cfg["seed"], a.repeats or cfg["repeats"]
    models = a.models or list(cfg["models"])
    if a.mode == "pilot":  # one task per category, chosen with the fixed seed
        cats = sorted({t["category"] for t in tasks})
        tasks = [random.Random(f"{seed}-pilot-{c}").choice([t for t in tasks if t["category"] == c]) for c in cats]
    out = a.out or os.path.join(HERE, "results", f"{a.mode}{'_dryrun' if a.dry_run else ''}.jsonl")
    os.makedirs(os.path.dirname(out), exist_ok=True)

    if not a.dry_run:
        missing = [cfg["models"][m]["api_key_env"] for m in models if not os.environ.get(cfg["models"][m]["api_key_env"])]
        if missing:
            sys.exit(f"Missing API key environment variables: {', '.join(missing)}")

    done = set()
    if os.path.exists(out):
        done = {json.loads(l)["run_id"] for l in open(out, encoding="utf-8") if l.strip()}
    jobs = [{"run_id": f"{a.mode}|{t['task_id']}|{c}|{m}|{r}", "mode": a.mode, "task": t, "condition": c, "model": m, "repeat": r}
            for t in tasks for c in cfg["conditions"] for m in models for r in range(1, repeats + 1)]
    random.Random(seed).shuffle(jobs)  # random order, so time-of-day effects do not line up with a condition
    todo = [j for j in jobs if j["run_id"] not in done]
    print(f"{a.mode}: {len(tasks)} tasks x {len(cfg['conditions'])} conditions x {len(models)} models x {repeats} repeats "
          f"= {len(jobs)} calls; {len(done & {j['run_id'] for j in jobs})} already done; {len(todo)} to run -> {out}")

    lock, n_ok, failures = threading.Lock(), [0], []

    def work(job):
        try:
            rec = run_job(job, cfg, a.dry_run)
            with lock:
                with open(out, "a", encoding="utf-8") as f:
                    f.write(json.dumps(rec, ensure_ascii=False) + "\n")
                n_ok[0] += 1
                if n_ok[0] % 20 == 0 or n_ok[0] == len(todo):
                    print(f"  {n_ok[0]}/{len(todo)}", flush=True)
        except Exception as e:  # leave it out of the file; a rerun will retry it
            with lock:
                failures.append((job["run_id"], str(e)[:300]))

    with ThreadPoolExecutor(max_workers=a.workers) as ex:
        list(ex.map(work, todo))
    print(f"finished: {n_ok[0]} written, {len(failures)} failed")
    for rid, err in failures[:10]:
        print("  FAILED", rid, "|", err)
    if failures:
        print("Rerun the same command to retry the failed calls.")


if __name__ == "__main__":
    main()
