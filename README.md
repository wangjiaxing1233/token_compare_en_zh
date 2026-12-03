# Chinese vs. English prompts: token usage in single-turn coding tasks

**Status (2026-12-02): design frozen, pilot done, main data not collected yet.**
This commit is made before the main run, so the design, the task set and the analysis plan below pre-date the main data. Only the 240-call pilot has been run.

A small, controlled experiment by Jiaxing Wang. It asks: when a large language model does the same coding task, how much does the
number of tokens change if the request is written in Chinese instead of English, and is that difference the same across models?

## Relation to prior work

This is a **replication and extension**, not a first study.

- Ren et al. (2026, [arXiv:2604.14210](https://arxiv.org/abs/2604.14210)) already compared Chinese and English prompts on 50 SWE-bench Lite
  tasks with three models, in an agentic multi-turn setting, and reported token cost and success rate.
- This project repeats the basic comparison in a **single-turn** setting, and adds a **2x2 design** that separates the language of the
  task statement from the language the model is asked to answer in. In an agentic run most tokens come from accumulated context, so
  that separation cannot be made there.

Other related work and its verification status are listed in the design document.

## Design in brief

| Item | Choice |
| --- | --- |
| Conditions | 2x2: prompt language (zh/en) x requested answer language (zh/en). One shared English system prompt; only its last word changes (`Answer in English.` / `Answer in Chinese.`) |
| Models | Claude Sonnet 5.5, GPT-6 Sol, Gemini 4 Carbon, Qwen4-Max, each at its lowest available thinking setting (see `config.json`) |
| Tasks | 68 Python tasks in 5 categories, all taken verbatim from public sources (see `data/SOURCES.md`) |
| Repeats | 3 per task x condition x model; 3,264 calls in the full run, 240 in the pilot |
| Unit of analysis | The task (68 per model), not the call |
| Token counts | Taken from each API's `usage` field; raw responses are stored |

### Confirmatory tests (fixed before data collection)

Eight two-sided tests form one family, controlled at 0.05 with the Holm method. For each task and model, token counts are averaged over
repeats and log-transformed; `L1..L4` are the logs for conditions C1..C4 (C1 en/en, C2 zh/zh, C3 zh prompt/en answer, C4 en prompt/zh answer).

| Test | Quantity | Tokens used | Method |
| --- | --- | --- | --- |
| T1-T4 | End-to-end `E = L2 - L1`, one test per model | input + billed output | one-sample t-test over 68 tasks |
| T5 | Whether `E` differs across the four models | input + billed output | Friedman test, tasks as blocks |
| T6 | Prompt language `P = 1/2[(L3-L1)+(L2-L4)]`, averaged over models | input | one-sample t-test |
| T7 | Answer language `A = 1/2[(L4-L1)+(L2-L3)]`, averaged over models | billed output | one-sample t-test |
| T8 | Interaction `I = (L2-L4)-(L3-L1)`, averaged over models | billed output | one-sample t-test |

Each t-test is accompanied by a Wilcoxon signed-rank test as a robustness check. Confidence intervals use a task-level bootstrap.
The smallest effect of interest is a 5% difference in tokens. Everything else (per-category results, correctness, cost,
visible-output versions of the same quantities, mixed-effects models) is exploratory or descriptive and will be labelled as such.
Truncated or wrong-language answers are kept in the main analysis and removed only in a sensitivity analysis.

## Tasks and attribution

| Category | Tasks | Source | Licence |
| --- | --- | --- | --- |
| Function completion | 20 | HumanEval-XL (Python), English and Chinese prompts as published | MIT |
| Basic programming | 20 | MBPP, hand-verified subset | CC BY 4.0 |
| Bug repair | 10 | QuixBugs (Python) | MIT-style |
| Code explanation | 10 | HumanEval code, task format of HumanEvalExplain | MIT |
| System design | 8 | The System Design Primer | CC BY 4.0 |

Tasks were sampled with a fixed seed (20261202) before any model output was seen. English task content is unchanged.
Per-task origin, licence and every modification are in [`data/SOURCES.md`](data/SOURCES.md); copyright notices are in
[`THIRD_PARTY_NOTICES.md`](THIRD_PARTY_NOTICES.md). The build scripts in `build/` reproduce `data/tasks.json` from the sources.

## Running it

See [`README_RUN.md`](README_RUN.md) (in Chinese). In short:

```bash
pip install requests
python run_experiment.py --mode pilot --dry-run   # no API calls
python run_experiment.py --mode pilot             # 240 calls
python check_pilot.py results/pilot.jsonl
python run_experiment.py --mode full              # 3,264 calls
```

## Known limitations

- Single-turn question answering only; results do not transfer to agentic coding, where reading files and tool output dominates token use.
- Thinking settings are not symmetric: Gemini 4 Carbon has no setting that turns thinking off (lowest level is `low`), the other three do. Comparisons are made within a model.
- "Answer language" is manipulated by one word in the system prompt, so it measures the effect of asking for an answer in that language.
- Chinese task statements come from two origins: HumanEval-XL ships its own Chinese prompts (with visible machine-translation artefacts); MBPP and system-design statements were translated for this project.
- The API request formats in `run_experiment.py` were written from vendor documentation and had only been dry-run at the time of this commit.
- Public benchmark problems are probably in the models' training data, which mainly affects correctness, not token counts.
- One Chinese-developed model, 68 tasks, Simplified Chinese, Python only.

## Changes after the design freeze

| Date | Change | Reason |
| --- | --- | --- |
| 2026-12-02 | Third model changed from Gemini 4 Argon to Gemini 4 Carbon (`gemini-4-carbon`) | The API returned 404: Argon is no longer available to new users. Changed before any data for this model was collected; same vendor, price and thinking levels |

## Pilot (2026-12-02, 240 calls, not part of the main data)

- All four APIs returned the requested model identifier; no truncated or empty answers.
- Run-to-run variation of output tokens: median coefficient of variation 8.4%, so 3 repeats are kept.
- Claude Sonnet 5.5 and GPT-6 Sol reported 0 thinking tokens. Gemini 4 Carbon and Qwen4-Max did not report a thinking-token count at all, so "visible output" cannot be computed for them.
- Qwen4-Max answered in English in only 7 of 15 calls when given a Chinese prompt and asked to answer in English. Prompts are not changed; compliance is reported as a result.

## Use of AI assistance

The experimental design, the code, the Chinese translation drafts and this README were drafted with the help of an AI assistant (Claude).
The author reviewed them and is responsible for the content. Translations are marked in `data/SOURCES.md`.

## Licence

Code in this repository: MIT (see `LICENSE`). Task content from third parties stays under its original licence (see `THIRD_PARTY_NOTICES.md`).
