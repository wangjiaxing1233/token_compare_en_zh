"""Runs each source's own reference solution against its own tests (algo, impl), in a subprocess with a timeout."""
import json, subprocess, sys, tempfile, os
T = json.load(open(sys.argv[1], encoding="utf-8"))["tasks"]
ok = {"algo": 0, "impl": 0}; bad = []
for t in T:
    e = t["eval"]
    if t["category"] == "algo":
        prog = e["reference_program"] + "\n" + e["test"] + f"\ncheck({e['entry_point']})\n"
    elif t["category"] == "impl":
        prog = e["reference_solution"] + "\n" + "\n".join(e["test_imports"] + e["test_list"]) + "\n"
    else:
        continue
    with tempfile.TemporaryDirectory() as d:
        p = os.path.join(d, "prog.py"); open(p, "w", encoding="utf-8").write(prog)
        r = subprocess.run([sys.executable, "-I", p], capture_output=True, text=True, timeout=30, cwd=d)
    if r.returncode == 0: ok[t["category"]] += 1
    else: bad.append((t["task_id"], t["source_id"], r.stderr.strip().split("\n")[-1][:200]))
print(ok, "failed:", bad)
