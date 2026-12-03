# 运行说明

本目录是“中英文提示词 token 消耗对比实验”的全部代码和数据。设计依据见说明书 v4。

## 目录

| 路径 | 内容 |
| --- | --- |
| `data/tasks.json` | 68 道任务，中英文两个版本，带来源和评测信息 |
| `data/SOURCES.md` | 逐题来源表、许可和应引用的文献 |
| `data/tasks_review.md` | 审题用的中英文对照 |
| `config.json` | 四个模型的冻结配置：model ID、思考设置、输出上限、usage 映射规则 |
| `run_experiment.py` | 调用四家 API，每次调用在结果文件中追加一行 |
| `check_pilot.py` | 按说明书第 9 节的清单检查 pilot 结果 |
| `build/` | 抽样和生成任务集的脚本，用于复现 `tasks.json` |
| `results/` | 结果文件（运行后生成） |

## 第一步：准备环境

需要 Python 3.9 或更高版本。在 Terminal 中进入本目录后执行：

```bash
pip install requests
```

## 第二步：不花钱的空跑

```bash
python run_experiment.py --mode pilot --dry-run
python check_pilot.py results/pilot_dryrun.jsonl
```

空跑不调用任何 API，用假数据走完整个流程。看到 `finished: 240 written, 0 failed` 就说明环境正常。

## 第三步：设置 API key

在四家平台各生成一个 API key，然后在 Terminal 中设置环境变量（只在当前窗口有效）：

```bash
export ANTHROPIC_API_KEY="..."
export OPENAI_API_KEY="..."
export GEMINI_API_KEY="..."
export DASHSCOPE_API_KEY="..."     # 阿里云 Model Studio 国际站（新加坡）的 key
```

不要把 key 写进任何文件，也不要提交到 GitHub。结果文件里不会保存 key。

## 第四步：Pilot

建议先一个模型一个模型地跑，方便定位问题：

```bash
python run_experiment.py --mode pilot --models M1
python run_experiment.py --mode pilot --models M2
python run_experiment.py --mode pilot --models M3
python run_experiment.py --mode pilot --models M4
python check_pilot.py results/pilot.jsonl
```

每个模型 60 次调用，四个模型共 240 次。`check_pilot.py` 最后一段会列出按预先规定的规则需要采取的动作；显示 `none` 就可以进入正式实验。

脚本可以随时中断，重新执行同一条命令会跳过已完成的调用，只补跑失败和未跑的。

## 第五步：正式实验

正式实验前先把本目录提交到公开的 GitHub 仓库，留下早于数据的时间戳。然后：

```bash
python run_experiment.py --mode full
```

共 3,264 次调用。M3（Gemini）的调用需在 48 小时内完成，可以用 `--models M3` 单独集中跑。
如果 pilot 的检查结果要求把重复次数增加到 5，加上 `--repeats 5`。

## 需要知道的限制

- **四家 API 的请求格式没有经过真实调用验证。** 脚本是按 12 月 2 日查到的官方文档写的，编写环境里没有 API key，只做过空跑。第一次真实调用如果返回 `HTTP 400` 之类的错误，通常是某个参数名或接口路径需要调整，把报错原文记下来再改 `config.json` 或请求构造部分。
- **Gemini 的接口最不确定。** 文档原页当时无法打开，脚本用的是 `generateContent` 接口和 `thinkingConfig.thinkingLevel` 参数。如果报错，对照 Google 的文档确认接口和参数名。
- **usage 的映射规则写在 `config.json` 的 `usage_mapping` 里**，pilot 时请打开一条 `raw_response` 对照确认，尤其是 M1 是否报告思考 token。每条结果都保存了完整的原始响应，映射规则有误时改完重新解析即可，不需要重新调用。
- **回答语言的判断是一个简单规则**：去掉代码块后，中文字符占字母总数 20% 以上记为中文。它用于统计语言合规率，不影响 token 数。
