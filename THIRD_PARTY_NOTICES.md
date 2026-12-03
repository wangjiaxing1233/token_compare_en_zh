# Third-party content

`data/tasks.json`, `data/tasks_review.md` and `build/sampled.json` contain task content from the sources below.
Licences were read from the original repositories on 2026-12-02. Per-task origin and modifications: `data/SOURCES.md`.

| Source | Copyright / author | Licence | What is used | Changes made |
| --- | --- | --- | --- | --- |
| [HumanEval-XL](https://github.com/FloatAI/HumanEval-XL) | Copyright (c) 2024 FloatAI | MIT (repository LICENSE file; the Hugging Face dataset card lists Apache-2.0) | 20 Python problems: English and Chinese prompts, reference solutions, tests | Sampled; one wrapper sentence added |
| [HumanEval](https://github.com/openai/human-eval) | Copyright (c) OpenAI | MIT | 10 problems: code, docstrings as reference descriptions, tests | Sampled; entry-function docstring removed from the code shown to the model, following HumanEvalExplain |
| [MBPP](https://github.com/google-research/google-research/tree/master/mbpp) | Google Research (Austin et al., 2021) | CC BY 4.0 | 20 problems from the sanitized subset: task text, reference code, tests | Sampled; task text translated into Chinese; one wrapper sentence added |
| [QuixBugs](https://github.com/jkoppel/QuixBugs) | Copyright 2017-2019 James Koppel | MIT-style licence file; see also `legal_notes.txt` in that repository about the origin of the Quixey Challenge programs | 10 Python programs: buggy and corrected versions | Sampled; one wrapper sentence added |
| [The System Design Primer](https://github.com/donnemartin/system-design-primer) | Copyright 2017 Donne Martin | CC BY 4.0 | 8 exercises: title, "Use cases" and "Constraints and assumptions" sections | Excerpted; translated into Chinese |

The task format and instruction for the code-explanation category follow HumanEvalExplain from HumanEvalPack
([OctoPack](https://github.com/bigcode-project/octopack), MIT, Copyright (c) 2023 Muennighoff), with the character limit removed.

CC BY 4.0: https://creativecommons.org/licenses/by/4.0/

## MIT permission notice (applies to the MIT-licensed sources above)

Permission is hereby granted, free of charge, to any person obtaining a copy of this software and associated documentation files
(the "Software"), to deal in the Software without restriction, including without limitation the rights to use, copy, modify, merge,
publish, distribute, sublicense, and/or sell copies of the Software, and to permit persons to whom the Software is furnished to do so,
subject to the following conditions:

The above copyright notice and this permission notice shall be included in all copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF
MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR
ANY CLAIM, DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM, OUT OF OR IN CONNECTION WITH
THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE SOFTWARE.
