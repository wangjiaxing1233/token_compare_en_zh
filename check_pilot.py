"""Checks a results file against the pilot checklist in section 9 of the design document.

  python check_pilot.py results/pilot.jsonl
Prints one block per check and a final list of the pre-agreed actions that apply.
"""
import json, statistics, sys
from collections import defaultdict

path = sys.argv[1] if len(sys.argv) > 1 else "results/pilot.jsonl"
R = [json.loads(l) for l in open(path, encoding="utf-8") if l.strip()]
models = sorted({r["model"] for r in R})
actions = []
print(f"{len(R)} calls in {path}\n")

print("1. Calls per model and condition")
cnt = defaultdict(int)
for r in R:
    cnt[(r["model"], r["condition"])] += 1
for m in models:
    print("  ", m, {c: cnt[(m, c)] for c in ["C1", "C2", "C3", "C4"]})

print("\n2. Model identifier returned by the API")
for m in models:
    ids = sorted({str(r["model_id_returned"]) for r in R if r["model"] == m})
    req = next(r["model_id_requested"] for r in R if r["model"] == m)
    print(f"   {m}: requested {req}; returned {ids}")
    if len(ids) > 1:
        actions.append(f"{m}: more than one returned model identifier -> rerun this model completely")
    elif ids != [req]:
        actions.append(f"{m}: returned identifier differs from the requested one -> record it and mention it in the write-up")

print("\n3. Thinking tokens (expected: none for M1, M2, M4; some for M3)")
for m in models:
    vals = [r["reasoning_tokens"] for r in R if r["model"] == m]
    rep = [v for v in vals if v is not None]
    print(f"   {m}: reported in {len(rep)}/{len(vals)} calls; "
          + (f"median {statistics.median(rep)}, max {max(rep)}" if rep else "not reported (null)"))
    if m != "M3" and rep and max(rep) > 0:
        actions.append(f"{m}: thinking tokens appear despite the lowest setting -> keep the setting, report billed and visible output for this model")
    if not rep:
        actions.append(f"{m}: thinking tokens not reported -> open one raw_response and confirm the usage mapping rule in config.json")

print("\n4. Cached input tokens (expected: 0 or null)")
for m in models:
    c = [r["cached_input_tokens"] for r in R if r["model"] == m and r["cached_input_tokens"]]
    print(f"   {m}: non-zero in {len(c)} calls")
    if c:
        actions.append(f"{m}: cached tokens are non-zero -> flag these calls; input tokens stay as the full count")

print("\n5. Truncation rate")
for m in models:
    rows = [r for r in R if r["model"] == m]
    rate = sum(r["truncated"] for r in rows) / len(rows)
    print(f"   {m}: {rate:.1%}")
    if rate > 0.01:
        actions.append(f"{m}: truncation above 1% -> double max_output_tokens in config.json and rerun this model's pilot")

print("\n6. Answer-language compliance by condition (share of calls answered in the requested language)")
for m in models:
    line = {}
    for c in ["C1", "C2", "C3", "C4"]:
        rows = [r for r in R if r["model"] == m and r["condition"] == c and r["language_ok"] is not None]
        line[c] = f"{sum(r['language_ok'] for r in rows) / len(rows):.0%}" if rows else "n/a"
    print("  ", m, line)
print("   (Low compliance is reported as a result; prompts are not changed.)")

print("\n7. Empty answers and missing token counts")
for m in models:
    rows = [r for r in R if r["model"] == m]
    empty = sum(not r["output_text"].strip() for r in rows)
    miss = sum(r["input_tokens"] is None or r["output_tokens_billed"] is None for r in rows)
    print(f"   {m}: empty answers {empty}, missing counts {miss}")
    if empty or miss:
        actions.append(f"{m}: empty answers or missing counts -> inspect raw_response and fix the parser/mapping (no new calls needed)")

print("\n8. Run-to-run variation of billed output tokens (coefficient of variation across repeats)")
groups = defaultdict(list)
for r in R:
    if r["output_tokens_billed"]:
        groups[(r["model"], r["task_id"], r["condition"])].append(r["output_tokens_billed"])
cvs = [statistics.stdev(v) / statistics.mean(v) for v in groups.values() if len(v) >= 2 and statistics.mean(v) > 0]
if cvs:
    med = statistics.median(cvs)
    print(f"   median CV = {med:.1%} over {len(cvs)} task-condition-model cells")
    if med > 0.20:
        actions.append("median CV above 20% -> run the full experiment with --repeats 5")

print("\n9. Median tokens per call (for the budget)")
for m in models:
    rows = [r for r in R if r["model"] == m and r["input_tokens"] is not None and r["output_tokens_billed"] is not None]
    if rows:
        print(f"   {m}: input {statistics.median(r['input_tokens'] for r in rows):.0f}, billed output {statistics.median(r['output_tokens_billed'] for r in rows):.0f}; "
              f"totals: input {sum(r['input_tokens'] for r in rows)}, output {sum(r['output_tokens_billed'] for r in rows)}")

print("\nActions from the pre-agreed rules:")
print("\n".join("  - " + x for x in actions) if actions else "  none - the configuration held up; proceed to the full run")
