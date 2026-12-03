"""Builds tasks.json, SOURCES.md and tasks_review.md from sampled.json plus the Chinese translations.
English task content is used verbatim from the sources; only translations and one wrapper sentence per
category are added. Usage: python3 -I build.py sampled.json zh_design.txt outdir"""
import json, re, sys
from collections import Counter

sampled, zh_design_path, out = sys.argv[1], sys.argv[2], sys.argv[3]
S = json.load(open(sampled, encoding="utf-8"))

ZH_MBPP = {
    "99": "编写一个函数，把给定的十进制数转换为等价的二进制数，用不含前导零的字符串表示。",
    "128": "编写一个函数，从给定的单词列表中找出长度超过 n 个字符的单词。",
    "171": "编写一个函数，根据边长求正五边形的周长。",
    "267": "编写一个 Python 函数，接受一个整数 n，返回前 n 个奇自然数的平方和。",
    "398": "编写一个函数，计算给定列表中每个数的各位数字之和。",
    "406": "编写一个 Python 函数，判断给定数字的奇偶性是否为奇。",
    "426": "编写一个函数，筛选出奇数。",
    "431": "编写一个函数，接受两个列表，如果它们至少有一个共同元素则返回 true。",
    "447": "编写一个函数，求列表中各个元素的立方。",
    "452": "编写一个函数，如果给定金额的销售有亏损则给出亏损金额，否则返回 0。",
    "462": "编写一个函数，找出给定列表中元素的所有可能组合。",
    "470": "编写一个函数，求给定元组中相邻元素两两相加的结果。",
    "556": "编写一个 Python 函数，统计异或值为奇数的数对的个数。",
    "583": "编写一个函数，返回第 n 个卡塔兰数。",
    "589": "编写一个函数，找出两个给定数字之间的完全平方数。",
    "635": "编写一个函数，对给定的列表排序。",
    "641": "编写一个函数，求第 n 个九边形数。",
    "724": "编写一个函数，接受底数和指数作为参数，计算底数的指定次幂的各位数字之和。",
    "725": "编写一个函数，提取给定字符串中引号 \" \" 之间的值。",
    "782": "编写一个 Python 函数，求所有奇数长度子数组的和。https://www.geeksforgeeks.org/sum-of-all-odd-length-subarrays/",
}

# One wrapper sentence per category (the only self-written English text).
WRAP = {
    "algo": ("Complete the following Python function.", "请补全下面的 Python 函数。"),
    # MBPP's own prompt format (Austin et al., 2021) ends with "Your code should pass these tests:"
    "impl": ("Your code should pass these tests:", "你的代码应通过以下测试："),
    "bugfix": ("The following Python program contains a bug on a single line. Find and fix the bug, and provide the corrected program.",
               "下面的 Python 程序中有一行存在 bug。请找出并修复这个 bug，并给出修正后的程序。"),
    # HumanEvalExplain's instruction with the character limit removed
    "explain": ("Provide a concise natural language description of the code.", "请用简洁的自然语言描述这段代码。"),
}

zh_design = {}
for block in open(zh_design_path, encoding="utf-8").read().split("@@@@ ")[1:]:
    head, body = block.split("\n", 1)
    sid, title = [x.strip() for x in head.split("|", 1)]
    zh_design[sid] = (title, body.strip("\n") + "\n")


def fence(code):
    return "```python\n" + code.rstrip("\n") + "\n```"


tasks, n = [], Counter()
for t in S["tasks"]:
    c = t["category"]; n[c] += 1
    r = {"task_id": f"{c}_{n[c]:02d}", "category": c, "source_dataset": t["source_dataset"], "source_id": t["source_id"],
         "source_url": t["source_url"], "license": t["license"]}
    if c == "algo":
        r["prompt_en"] = WRAP[c][0] + "\n\n" + fence(t["body_en"])
        r["prompt_zh"] = WRAP[c][1] + "\n\n" + fence(t["body_zh"])
        r["modifications"] = "English and Chinese prompts taken verbatim from HumanEval-XL; added one wrapper sentence"
        r["eval"] = {"type": "humaneval_check", "entry_point": t["entry_point"], "test": t["test"], "reference_solution": t["reference_solution"],
                     "reference_program": t["body_en"] + t["reference_solution"]}
    elif c == "impl":
        tests = "\n".join(t["test_imports"] + t["test_list"])
        r["prompt_en"] = t["text_en"] + " " + WRAP[c][0] + "\n\n" + fence(tests)
        r["prompt_zh"] = ZH_MBPP[t["source_id"]] + WRAP[c][1] + "\n\n" + fence(tests)
        r["modifications"] = "English task text and tests verbatim from MBPP; Chinese task text translated for this study; prompt uses MBPP's 'Your code should pass these tests' format"
        r["eval"] = {"type": "asserts", "test_imports": t["test_imports"], "test_list": t["test_list"], "reference_solution": t["reference_solution"]}
    elif c == "bugfix":
        r["prompt_en"] = WRAP[c][0] + "\n\n" + fence(t["code"])
        r["prompt_zh"] = WRAP[c][1] + "\n\n" + fence(t["code"])
        r["modifications"] = "Program file used verbatim in both languages (including its English docstring); added one wrapper sentence"
        r["eval"] = {"type": "quixbugs_pytest", "program": t["source_id"], "test_file": t["test_file"], "reference_solution": t["reference_solution"]}
    elif c == "explain":
        r["prompt_en"] = WRAP[c][0] + "\n\n" + fence(t["code"])
        r["prompt_zh"] = WRAP[c][1] + "\n\n" + fence(t["code"])
        r["modifications"] = ("Code = HumanEval prompt with the entry function's docstring removed + canonical solution, following the HumanEvalExplain construction; "
                              "instruction is HumanEvalExplain's with the 'using at most N characters' limit removed; Chinese instruction translated for this study")
        r["eval"] = {"type": "none", "reference_description": t["reference_description"], "entry_point": t["entry_point"], "test": t["test"]}
    elif c == "design":
        zt, zb = zh_design[t["source_id"]]
        r["prompt_en"] = "# " + t["title_en"] + "\n\n" + t["body_en"]
        r["prompt_zh"] = "# " + zt + "\n\n" + zb
        r["modifications"] = "Title plus the 'Use cases' and 'Constraints and assumptions' sections verbatim (solution sections not shown); Chinese version translated for this study; no wrapper sentence"
        r["eval"] = {"type": "none", "reference_solution_url": t["reference_solution_url"]}
    tasks.append(r)

# ---------------------------------------------------------------- checks
code_re = re.compile(r"```python\n(.*?)```", re.S)
for r in tasks:
    ce, cz = code_re.findall(r["prompt_en"]), code_re.findall(r["prompt_zh"])
    if r["category"] in ("impl", "bugfix", "explain"):
        assert ce == cz and len(ce) == 1, r["task_id"]
    if r["category"] == "algo":  # only the natural-language docstring may differ: signatures and doctest lines must match
        sig = lambda s: [l for l in s.split("\n") if l.lstrip().startswith(("def ", "from ", "import ", ">>>"))]
        assert sig(ce[0]) == sig(cz[0]), r["task_id"]
    if r["category"] == "design":
        le, lz = r["prompt_en"].rstrip("\n").split("\n"), r["prompt_zh"].rstrip("\n").split("\n")
        assert len(le) == len(lz), (r["task_id"], len(le), len(lz))
        lead = lambda l: re.match(r"^(\s*(?:[*#]+\s)?)", l).group(1)
        for a, b in zip(le, lz):
            assert lead(a) == lead(b) and (a.strip() == "") == (b.strip() == ""), (r["task_id"], a, b)
            assert re.findall(r"`[^`]*`", a) == re.findall(r"`[^`]*`", b), (r["task_id"], a, b)
            assert re.findall(r"\(https?://[^)]*\)", a) == re.findall(r"\(https?://[^)]*\)", b), (r["task_id"], a, b)
    for k in ("source_dataset", "source_id", "source_url", "license", "modifications"):
        assert r[k], (r["task_id"], k)
assert len({(r["source_dataset"], r["source_id"]) for r in tasks}) == len(tasks) == 68

META = {
    "version": "v4",
    "sampling_seed": S["seed"],
    "sampling_rule": "random.Random(f'{seed}-{category}').sample(sorted ids, k); design uses all 8 exercises",
    "system_prompt_answer_en": "You are a programming assistant. Answer in English.",
    "system_prompt_answer_zh": "You are a programming assistant. Answer in Chinese.",
    "conditions": {"C1": {"prompt": "en", "answer": "en"}, "C2": {"prompt": "zh", "answer": "zh"},
                   "C3": {"prompt": "zh", "answer": "en"}, "C4": {"prompt": "en", "answer": "zh"}},
    "wrapper_sentences": {k: {"en": v[0], "zh": v[1]} for k, v in WRAP.items()},
    "source_commits": {"HumanEval-XL": "1e9301f6cfc2d3481a7f7e44569982285238ac99", "QuixBugs": "4257f44b0ff1181dedaedee6a447e133219fcebf",
                       "others": "downloaded 2026-12-02 from the default branch"},
    "translation_note": "Chinese translations of MBPP task texts, System Design Primer statements and wrapper sentences were drafted with AI assistance and need human review.",
}
json.dump({"meta": META, "tasks": tasks}, open(f"{out}/tasks.json", "w", encoding="utf-8"), ensure_ascii=False, indent=2)

# ---------------------------------------------------------------- SOURCES.md
CITE = {
    "HumanEval-XL (python)": "Peng, Chai, Li. HumanEval-XL: A Multilingual Code Generation Benchmark for Cross-lingual Natural Language Generalization. LREC-COLING 2024. (Based on HumanEval: Chen et al., 2021.)",
    "MBPP (sanitized)": "Austin et al. Program Synthesis with Large Language Models. 2021. arXiv:2108.07732.",
    "QuixBugs (python)": "Lin, Koppel, Chen, Solar-Lezama. QuixBugs: A Multi-Lingual Program Repair Benchmark Set Based on the Quixey Challenge. 2017. (Verify against quixbugs.pdf in the repository.)",
    "HumanEval (used as in HumanEvalExplain / HumanEvalPack)": "Chen et al. Evaluating Large Language Models Trained on Code. 2021. Task format: Muennighoff et al. OctoPack: Instruction Tuning Code Large Language Models. ICLR 2024.",
    "System Design Primer": "Donne Martin. The System Design Primer. GitHub repository, https://github.com/donnemartin/system-design-primer.",
}
L = ["# Task sources", "",
     f"All {len(tasks)} tasks come from public datasets or public material. English task content is used verbatim. "
     f"Sampling used a fixed seed ({S['seed']}) before any model output was seen.", "",
     "## Sources, licences and citations", "",
     "| Source | Tasks | Licence | Cite |", "| --- | --- | --- | --- |"]
cnt = Counter(r["source_dataset"] for r in tasks); lic = {r["source_dataset"]: r["license"] for r in tasks}
for s in cnt:
    L.append(f"| {s} | {cnt[s]} | {lic[s]} | {CITE[s]} |")
L += ["", "Citation details were written from memory or repository pages and must be checked against the original papers before use.", "",
      "## Per-task table", "", "| Task | Category | Source | Original ID | Modifications |", "| --- | --- | --- | --- | --- |"]
for r in tasks:
    L.append(f"| {r['task_id']} | {r['category']} | {r['source_dataset']} | [{r['source_id']}]({r['source_url']}) | {r['modifications']} |")
open(f"{out}/SOURCES.md", "w", encoding="utf-8").write("\n".join(L) + "\n")

# ---------------------------------------------------------------- tasks_review.md
names = {"algo": "A. 算法题（HumanEval-XL，中英文均为题集原文）", "impl": "B. 基础编程题（MBPP，中文为本实验翻译）",
         "bugfix": "C. Bug 修复（QuixBugs，程序原样使用）", "explain": "D. 代码解释（HumanEval 代码，HumanEvalExplain 任务形式）",
         "design": "E. 系统设计（System Design Primer，中文为本实验翻译）"}
R = ["# 任务集 v4 审题文件", "", f"共 {len(tasks)} 题。需要你重点审阅的是 B 类和 E 类的中文翻译，以及下面 4 组包装语。", "",
     "## 包装语", ""]
for k, (e, z) in WRAP.items():
    R += [f"- **{k}** EN: {e}", f"  ZH: {z}"]
R += ["- **design**：无包装语，题面即标题加原文。", ""]
cur = None
for r in tasks:
    if r["category"] != cur:
        cur = r["category"]; R += [f"## {names[cur]}", ""]
    R += [f"### {r['task_id']} · {r['source_dataset']} · {r['source_id']}", "", "**EN**", "", r["prompt_en"], "", "**ZH**", "", r["prompt_zh"], "", "---", ""]
open(f"{out}/tasks_review.md", "w", encoding="utf-8").write("\n".join(R))
print("ok", Counter(r["category"] for r in tasks))
