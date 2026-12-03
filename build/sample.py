"""Fixed-seed sampling from the five public sources. Writes sampled.json (no translations yet)."""
import ast, gzip, json, os, random, re, sys
raw, out = sys.argv[1], sys.argv[2]
SEED = 20261202
def rng(name): return random.Random(f"{SEED}-{name}")

S = {"seed": SEED, "tasks": []}

# --- algo: HumanEval-XL python, 20 of 80
en = [json.loads(l) for l in open(f"{raw}/hexl/repo/data/python/English.jsonl", encoding="utf-8")]
zh = {json.loads(l)["task_id"]: json.loads(l) for l in open(f"{raw}/hexl/repo/data/python/Chinese.jsonl", encoding="utf-8")}
pick = sorted(rng("algo").sample(sorted(e["task_id"] for e in en), 20), key=lambda s: int(s.split("/")[1]))
by = {e["task_id"]: e for e in en}
algo_entry = set()
for tid in pick:
    e, z = by[tid], zh[tid]
    assert e["test"] == z["test"] and e["canonical_solution"] == z["canonical_solution"] and e["entry_point"] == z["entry_point"]
    algo_entry.add(e["entry_point"])
    S["tasks"].append({"category": "algo", "source_dataset": "HumanEval-XL (python)", "source_id": tid,
        "source_url": "https://github.com/FloatAI/HumanEval-XL/blob/main/data/python/",
        "license": "MIT (GitHub LICENSE); Hugging Face card lists Apache-2.0",
        "entry_point": e["entry_point"], "body_en": e["prompt"], "body_zh": z["prompt"],
        "reference_solution": e["canonical_solution"], "test": e["test"]})

# --- impl: MBPP sanitized, 20 of 427
mb = json.load(open(f"{raw}/mbpp/sanitized-mbpp.json", encoding="utf-8"))
ids = sorted(m["task_id"] for m in mb); byid = {m["task_id"]: m for m in mb}
for tid in sorted(rng("impl").sample(ids, 20)):
    m = byid[tid]
    S["tasks"].append({"category": "impl", "source_dataset": "MBPP (sanitized)", "source_id": str(tid),
        "source_url": "https://github.com/google-research/google-research/blob/master/mbpp/sanitized-mbpp.json",
        "license": "CC BY 4.0", "text_en": m["prompt"], "test_list": m["test_list"], "test_imports": m["test_imports"],
        "reference_solution": m["code"]})

# --- bugfix: QuixBugs python, 10 of 40
qb = f"{raw}/quixbugs/repo"
progs = sorted(f[:-3] for f in os.listdir(f"{qb}/python_programs") if f.endswith(".py") and not f.endswith("_test.py") and f != "node.py")
assert len(progs) == 40, len(progs)
for name in sorted(rng("bugfix").sample(progs, 10)):
    S["tasks"].append({"category": "bugfix", "source_dataset": "QuixBugs (python)", "source_id": name,
        "source_url": f"https://github.com/jkoppel/QuixBugs/blob/master/python_programs/{name}.py",
        "license": "MIT-style license file (c) James Koppel; see legal_notes.txt in the repository",
        "code": open(f"{qb}/python_programs/{name}.py", encoding="utf-8").read(),
        "reference_solution": open(f"{qb}/correct_python_programs/{name}.py", encoding="utf-8").read(),
        "test_file": f"python_testcases/test_{name}.py"})

# --- explain: HumanEval (as in HumanEvalExplain), 10 of the problems not used in algo
he = [json.loads(l) for l in gzip.open(f"{raw}/humaneval/HumanEval.jsonl.gz", "rt", encoding="utf-8")]
pool = sorted((h["task_id"] for h in he if h["entry_point"] not in algo_entry), key=lambda s: int(s.split("/")[1]))
byh = {h["task_id"]: h for h in he}
def strip_entry_docstring(prompt, solution, entry):
    src = prompt + solution
    tree = ast.parse(src)
    fn = [n for n in ast.walk(tree) if isinstance(n, ast.FunctionDef) and n.name == entry][-1]
    d = fn.body[0]
    assert isinstance(d, ast.Expr) and isinstance(d.value, ast.Constant) and isinstance(d.value.value, str)
    lines = src.split("\n")
    new = lines[: d.lineno - 1] + lines[d.end_lineno :]
    code = "\n".join(new)
    ast.parse(code)  # still valid Python
    return code.rstrip("\n") + "\n", d.value.value
for tid in sorted(rng("explain").sample(pool, 10), key=lambda s: int(s.split("/")[1])):
    h = byh[tid]
    code, doc = strip_entry_docstring(h["prompt"], h["canonical_solution"], h["entry_point"])
    S["tasks"].append({"category": "explain", "source_dataset": "HumanEval (used as in HumanEvalExplain / HumanEvalPack)", "source_id": tid,
        "source_url": "https://github.com/openai/human-eval/blob/master/data/HumanEval.jsonl.gz",
        "license": "MIT (HumanEval; HumanEvalPack is also MIT)", "entry_point": h["entry_point"],
        "code": code, "reference_description": doc, "test": h["test"]})

# --- design: System Design Primer, all 8
for name in ["pastebin", "twitter", "web_crawler", "mint", "social_graph", "query_cache", "sales_rank", "scaling_aws"]:
    md = open(f"{raw}/primer/{name}.md", encoding="utf-8").read()
    title = md.split("\n", 1)[0].lstrip("# ").strip()
    i = md.index("### Use cases"); j = md.index("## Step 2")
    S["tasks"].append({"category": "design", "source_dataset": "System Design Primer", "source_id": name,
        "source_url": f"https://github.com/donnemartin/system-design-primer/blob/master/solutions/system_design/{name}/README.md",
        "license": "CC BY 4.0", "title_en": title, "body_en": md[i:j].rstrip() + "\n",
        "reference_solution_url": f"https://github.com/donnemartin/system-design-primer/blob/master/solutions/system_design/{name}/README.md#step-2-create-a-high-level-design"})

json.dump(S, open(out, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
from collections import Counter
print(Counter(t["category"] for t in S["tasks"]))
for c in ["algo", "impl", "bugfix", "explain", "design"]:
    print(c, [t["source_id"] for t in S["tasks"] if t["category"] == c])
