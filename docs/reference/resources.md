# 资源主表

> 规则：阶段文件只列 3–6 个资源，**这里才是全量主表**。每条资源都要有类型、费用、硬件、许可、核验日；没有核验日的不算数。

## 0. 选课五问（拿任何一门课先问）

1. **它还新吗？** 概念类（数学、算法、教材）看“是否过时”；工具类（框架、平台、云服务）看“最近 12 个月”。
2. **有作业或评估吗？** 只有视频、没有练习的，最多当“补充”。
3. **前置是什么？** 需要 GPU、需要数学、需要 API key，先确认自己有没有。
4. **要花多少钱？** 课程免费不等于平台免费（Coursera 旁听/证书、Colab Pro、API 调用）。
5. **许可允许我做作品吗？** 无 license 的仓库，代码可以读，但别整段搬进作品集。

**资源卡字段**（新增资源必须填）：名称｜类型｜链接｜语言｜费用｜硬件｜工作量｜许可｜核验｜用法。

类型只有五种：`课程`（有视频/作业/评估）、`书`、`仓库`（代码/notebook）、`清单`（路线图/目录）、`工具/文档`。

核验列写 `2026-12` 表示本轮实测；带 `*` 表示站点长期稳定、本轮未逐页复验。

---

## 1. 综合路线图（看地图，不跟读）

| 资源 | 类型 | 链接 | 语言 | 费用 | 硬件 | 工作量 | 许可 | 核验 | 用法 |
|---|---|---|---|---|---|---|---|---|---|
| mlabonne/llm-course | 清单 | https://github.com/mlabonne/llm-course | 英 | 免费 | — | 2h 浏览 | Apache-2.0 | 2026-12 | 看 LLM 全景，选方向 |
| ashishps1/learn-ai-engineering | 清单 | https://github.com/ashishps1/learn-ai-engineering | 英 | 免费 | — | 2h 浏览 | GPL-3.0 | 2026-12 | 工程侧知识地图 |
| mrdbourke/machine-learning-roadmap | 清单 | https://github.com/mrdbourke/machine-learning-roadmap | 英 | 免费 | — | 1h | 见仓库 | 2026-12* | 入门路径图 |
| 0voice 1000Projects | 清单 | https://github.com/0voice/awesome-2026-AI-Machine-Learning-1000Projects | 英/中 | 免费 | — | 浏览 | 无 license | 2026-12 | 找项目灵感；不承诺质量 |

## 2. 数学与可视化

| 资源 | 类型 | 链接 | 语言 | 费用 | 硬件 | 工作量 | 许可 | 核验 | 用法 |
|---|---|---|---|---|---|---|---|---|---|
| 3Blue1Brown 线代 / 微积分 | 课程 | [线代](https://www.3blue1brown.com/topics/linear-algebra)；[微积分](https://www.3blue1brown.com/topics/calculus) | 英（中字） | 免费 | — | 8h | 见站 | 2026-12* | 建立直觉，不替代推导 |
| Mathematics for Machine Learning | 书 | https://mml-book.github.io/ | 英 | 免费 PDF | — | 20–30h | 见书 | 2026-12* | 查阅，不从头读到尾 |
| Interactive Linear Algebra | 书 | https://textbooks.math.gatech.edu/ila/ | 英 | 免费在线 | — | 10h | 见站 | 2026-12* | 线代补课 |
| dair-ai/Mathematics-for-ML | 清单 | https://github.com/dair-ai/Mathematics-for-ML | 英 | 免费 | — | 2h | 见仓库 | 2026-12 | 查漏 |
| jonkrohn/ML-foundations | 仓库 | https://github.com/jonkrohn/ML-foundations | 英 | 免费 | CPU | 15h | MIT | 2026-12（2024-11 停更） | 习题册；报错先查 PyTorch 版本 |
| VizGrad | 工具 | https://pypi.org/project/vizgrad/ | 英 | 免费 | — | 1h | MIT | 2026-12（0.1.2，alpha） | 实验性可视化，别当主线 |
| Khan Academy | 课程 | https://www.khanacademy.org/math | 英/中（覆盖不全） | 免费 | — | 按需 | 平台条款 | 2026-12* | 补初等数学；以英文版为准 |
| 李宏毅机器学习 | 课程 | https://speech.ee.ntu.edu.tw/~hylee/ml/2023-spring.php | 中 | 免费 | CPU | 40h+ | 平台条款 | 2026-12* | 中文系统课，按年份找最新 |

## 3. Python 与数据

| 资源 | 类型 | 链接 | 语言 | 费用 | 硬件 | 工作量 | 许可 | 核验 | 用法 |
|---|---|---|---|---|---|---|---|---|---|
| Python 官方教程（中文） | 文档 | https://docs.python.org/zh-cn/3/tutorial/ | 中 | 免费 | — | 10h | PSF | 2026-12* | 阶段 1 主线 |
| Kaggle Learn: Python | 课程 | https://www.kaggle.com/learn/python | 英 | 免费（需账号） | — | 5h | 平台条款 | 2026-12 | 交互练习 |
| pandas 10 分钟 | 文档 | https://pandas.pydata.org/docs/user_guide/10min.html | 英 | 免费 | — | 1h | BSD-3 | 2026-12 | 速查 |
| Kaggle Learn: Pandas | 课程 | https://www.kaggle.com/learn/pandas | 英 | 免费（需账号） | — | 4h | 平台条款 | 2026-12 | 练习 |
| SQLBolt | 课程 | https://sqlbolt.com/ | 英 | 免费，无需登录 | — | 4h | 站点条款 | 2026-12 | 阶段 1 SQL 主线（18 课） |
| Mode SQL Tutorial | 课程 | https://mode.com/sql-tutorial/ | 英 | 免费（需账号） | — | 6h | 站点条款 | 2026-12* | 进阶：窗口函数/CTE |
| seaborn 教程 | 文档 | https://seaborn.pydata.org/tutorial.html | 英 | 免费 | — | 4h | BSD-3 | 2026-12* | 阶段 3 可视化 |
| Kaggle Learn: Data Cleaning | 课程 | https://www.kaggle.com/learn/data-cleaning | 英 | 免费（需账号） | — | 3h | 平台条款 | 2026-12 | 阶段 3 EDA 配套 |
| Kaggle Learn: Data Visualization | 课程 | https://www.kaggle.com/learn/data-visualization | 英 | 免费（需账号） | — | 4h | 平台条款 | 2026-12 | 阶段 3 可视化 |
| Think Stats 3e | 书 | https://greenteapress.com/wp/think-stats-3e | 英 | 免费在线 | — | 10h | CC BY-NC | 2026-12* | 阶段 3 统计配套 |
| 42-AI/bootcamp_python | 题库 | https://github.com/42-AI/bootcamp_python | 英 | 免费 | — | 按需 | NOASSERTION | 2026-12 | 阶段 1 备选练习（TeX 源，2025-02 停更） |
| mayank953/python-ai-crash-course | 题库 | https://github.com/mayank953/python-ai-crash-course | 英 | 免费 | — | 按需 | 未标注 | 2026-12 | 阶段 1 备选练习（个人小仓库） |

## 4. 经典机器学习

| 资源 | 类型 | 链接 | 语言 | 费用 | 硬件 | 工作量 | 许可 | 核验 | 用法 |
|---|---|---|---|---|---|---|---|---|---|
| INRIA scikit-learn MOOC | 课程 | https://inria.github.io/scikit-learn-mooc/ | 英 | 免费 | CPU | 25–30h | CC-BY | 2026-12 | 阶段 4 主线；quiz 需在 fun-mooc 完成 |
| scikit-learn User Guide | 文档 | https://scikit-learn.org/stable/user_guide.html | 英 | 免费 | CPU | 查阅 | BSD-3 | 2026-12* | 手册，按需查 |
| scikit-learn Common pitfalls | 文档 | https://scikit-learn.org/stable/common_pitfalls.html | 英 | 免费 | — | 2h | BSD-3 | 2026-12* | 建模前必读 |
| ML-For-Beginners | 课程 | https://github.com/microsoft/ML-For-Beginners | 英 | 免费 | CPU | 12 周 / 26 课 | MIT | 2026-12 | 补充，只选 6 课 |
| handson-ml3 | 书 | https://github.com/ageron/handson-ml3 | 英 | 书付费 / notebook 免费 | CPU | 30h | 代码 Apache-2.0 | 2026-12* | 参考实现 |
| 李航《统计学习方法》+ AiPy | 书 | https://github.com/aialgorithm/AiPy | 中 | 书付费 / 代码免费 | — | 20h | 代码 MIT | 2026-12 | 理论补课（代码较旧） |

## 5. 深度学习

| 资源 | 类型 | 链接 | 语言 | 费用 | 硬件 | 工作量 | 许可 | 核验 | 用法 |
|---|---|---|---|---|---|---|---|---|---|
| karpathy/nn-zero-to-hero | 课程 | https://github.com/karpathy/nn-zero-to-hero | 英 | 免费 | 建议 GPU | 20–25h（9 视频） | MIT | 2026-12（2024-08 后停更） | 阶段 5 主线；内容常青 |
| PyTorch Tutorials | 文档 | https://pytorch.org/tutorials/ | 英/中 | 免费 | 建议 GPU | 8–12h | BSD-3 | 2026-12* | 训练循环与排错 |
| d2l.ai / zh.d2l.ai | 书 | [中文](https://zh.d2l.ai/)；[English](https://d2l.ai/) | 英/中 | 免费 | 建议 GPU | 40h | 见仓库 | 2026-12（2024-08 停更） | 参考，不从头刷 |
| fast.ai + fastbook | 课程 | [课程](https://course.fast.ai/)；[fastbook](https://github.com/fastai/fastbook) | 英 | 课程免费 / 书付费 | GPU（Colab） | 30h | 见站 | 2026-12 | 补充（自顶向下） |
| CS231n | 课程 | https://cs231n.github.io/ | 英 | 免费 | — | 30h | 站点条款 | 2026-12* | 选做，看 notes 不看旧视频 |
| AI-For-Beginners | 课程 | https://github.com/microsoft/AI-For-Beginners | 英 | 免费 | CPU | 12 周 / 24 课 | MIT | 2026-12 | 广度补充 |

## 6. LLM 与生成式 AI

| 资源 | 类型 | 链接 | 语言 | 费用 | 硬件 | 工作量 | 许可 | 核验 | 用法 |
|---|---|---|---|---|---|---|---|---|---|
| rasbt/LLMs-from-scratch | 书 | https://github.com/rasbt/LLMs-from-scratch | 英 | 书付费 / 代码免费 | 单卡 8–16GB | 40h | NOASSERTION | 2026-12 | 阶段 6A 主线（第 2–5 章） |
| HF LLM Course | 课程 | https://huggingface.co/learn/llm-course | 英 | 免费 | CPU / 免费 GPU | 20h | 见仓库 | 2026-12* | 概念与工具；**不发证书** |
| HF Agents Course | 课程 | https://huggingface.co/learn/agents-course | 英 | 免费（有证书） | CPU | 15h | 见仓库 | 2026-12* | 想要证书走这门 |
| llm-zoomcamp | 课程 | https://github.com/DataTalksClub/llm-zoomcamp | 英 | 免费 | 无需 GPU；API $1–5 | 10 周 | 见仓库 | 2026-12 | 阶段 6A 主线（M1/M2/M4；M3 是 Kestra 编排） |
| ai-agents-for-beginners | 课程 | https://github.com/microsoft/ai-agents-for-beginners | 英 | 免费 | 无需 GPU | 18 课 | MIT | 2026-12 | 阶段 6B-Agent 主线 |
| MCP 官方文档 | 文档 | https://modelcontextprotocol.io/ | 英 | 免费 | — | 3h | 见站 | 2026-12 | 写最小 server |
| RAG_Techniques | 仓库 | https://github.com/NirDiamant/RAG_Techniques | 英 | 免费 | — | 按需 | NOASSERTION | 2026-12 | 技巧字典，不是课程 |
| generative-ai-for-beginners | 课程 | https://github.com/microsoft/generative-ai-for-beginners | 英 | 免费 | 无需 GPU | 21 课 | MIT | 2026-12* | 概念补充 |
| datawhalechina/diy-llm | 课程 | https://github.com/datawhalechina/diy-llm | 中 | 免费 | 部分需 GPU | 40h | 无 license | 2026-12 | 中文系统课；代码复用前确认许可 |
| datawhalechina/self-llm | 课程 | https://github.com/datawhalechina/self-llm | 中 | 免费 | 需 GPU | 30h | 见仓库 | 2026-12* | 部署与微调 |
| datawhalechina/start-mllm | 课程 | https://github.com/datawhalechina/start-mllm | 中 | 免费 | 需 GPU | 20h | 见仓库 | 2026-12* | 多模态入门 |
| hiyouga/LLaMA-Factory | 工具 | https://github.com/hiyouga/LLaMA-Factory | 中/英 | 免费 | ≥16GB | 按需 | Apache-2.0 | 2026-12* | 微调 |
| huggingface/trl | 工具 | https://github.com/huggingface/trl | 英 | 免费 | ≥16GB | 按需 | Apache-2.0 | 2026-12* | 微调（代码级） |
| Qwen-VL / LLaVA | 工具 | https://huggingface.co/Qwen | 中/英 | 免费（API/本地） | API 或 GPU | 按需 | 见模型卡 | 2026-12* | 多模态评测 |

## 7. 评估与可靠性

| 资源 | 类型 | 链接 | 语言 | 费用 | 硬件 | 工作量 | 许可 | 核验 | 用法 |
|---|---|---|---|---|---|---|---|---|---|
| RAGAS | 工具 | https://docs.ragas.io/ | 英 | 免费（调用 LLM 有成本） | API | 4h | Apache-2.0 | 2026-12* | RAG 检索/忠实度指标 |
| DeepEval | 工具 | https://github.com/confident-ai/deepeval | 英 | 免费 | API / 本地模型 | 6h | Apache-2.0 | 2026-12 | 50+ 指标；按需选 5–8 个 |
| promptfoo | 工具 | https://github.com/promptfoo/promptfoo | 英 | 免费 | — | 4h | MIT | 2026-12* | 提示词回归测试 |
| LangSmith | 平台 | https://docs.smith.langchain.com/ | 英 | 免费层 | — | 4h | 平台条款 | 2026-12* | trace 与评测 |
| Langfuse | 平台 | https://langfuse.com/ | 英 | 开源自托管 / 云免费层 | — | 6h | MIT（核心） | 2026-12* | trace，可自托管 |

## 8. MLOps 与部署

| 资源 | 类型 | 链接 | 语言 | 费用 | 硬件 | 工作量 | 许可 | 核验 | 用法 |
|---|---|---|---|---|---|---|---|---|---|
| mlops-zoomcamp | 课程 | https://github.com/DataTalksClub/mlops-zoomcamp | 英 | 免费 | CPU | 10 周 | **无 license 文件** | 2026-12 | 阶段 7 主线；材料别商用 |
| Made-With-ML | 课程 | https://github.com/GokuMohandas/Made-With-ML | 英 | 免费 | CPU/GPU | 30h | MIT | 2026-12（2026-03 更新） | 参考；更新慢但可用 |
| vLLM | 文档 | https://docs.vllm.ai/en/stable/ | 英 | 免费 | GPU | 6h | Apache-2.0 | 2026-12* | 推理服务 |
| SGLang | 文档 | [仓库](https://github.com/sgl-project/sglang)；[文档](https://docs.sglang.ai/) | 英 | 免费 | GPU | 6h | Apache-2.0 | 2026-12* | 推理服务（高吞吐） |
| AutoAWQ / AutoGPTQ（含 MIT-AWQ 参考实现） | 工具 | [AutoAWQ](https://github.com/casper-hansen/AutoAWQ)；[llm-awq](https://github.com/mit-han-lab/llm-awq) | 英 | 免费 | GPU | 3h | Apache-2.0（AutoAWQ）/ MIT（llm-awq） | 2026-12* | 量化对比 |

## 9. 工具

| 资源 | 类型 | 链接 | 语言 | 费用 | 硬件 | 工作量 | 许可 | 核验 | 用法 |
|---|---|---|---|---|---|---|---|---|---|
| uv | 工具 | https://docs.astral.sh/uv/ | 英 | 免费 | — | 1h | MIT/Apache-2.0 | 2026-12* | Python 环境 |
| Pro Git（中文） | 书 | https://git-scm.com/book/zh/v2 | 中 | 免费 | — | 5h | CC BY-NC-SA | 2026-12* | 学 clone/commit/push 即可 |
| Ollama | 工具 | https://ollama.com/ | 英 | 免费 | 8GB 内存+ | 2h | MIT | 2026-12* | 本地跑小模型 |
| MLflow | 工具 | https://mlflow.org/docs/latest/ | 英 | 免费 | — | 3h | Apache-2.0 | 2026-12* | 实验记录 |
| Weights & Biases | 平台 | https://docs.wandb.ai/ | 英 | 免费层 | — | 2h | 平台条款 | 2026-12* | 训练曲线 |
| Obsidian | 工具 | https://obsidian.md/ | 中 | 免费 | — | 1h | 专有 | 2026-12* | 笔记 |

## 10. 已移除（别再引用）

| 条目 | 原因 |
|---|---|
| Google's Python Class | 2011 年代材料，可用性未确认，与“12 个月”规则冲突 |
| 阿里云《Pandas 入门指南》 | 含硬错误：称 `df.mean()` 遇 NaN 返回 NaN（pandas 默认 `skipna=True`）；`fillna(0).mean()` 会拉低均值 |
| “Georgia Tech EDA 指南”（指向学校门户首页） | 该页是站点门户，不是文章；EDA 材料改用 Kaggle Learn Data Cleaning / Data Visualization |
| mohd-faizy/Advanced-RAG-Systems | 3★，2026-05 后停更，不能当课程 |
| “DeEval” | 正确写法是 **DeepEval** |
| “约 60 种指标” | 官方口径是 **50+** |
| “HF LLM Course 提供证书” | 官方 FAQ 明确不发；要证书看 HF **Agents** Course |

## 11. 核验方法

- 时间：2026-12。
- 手段：GitHub API 拉 `pushed_at / stargazers_count / license`；对关键课程页做 HTTP 实测；本机出站网络受限，未逐页复验的标 `*`。
- 复核：每季度跑 `python scripts/check_links.py`；CI 每周自动跑（`.github/workflows/link-check.yml`）。
- 发现坏链/过期资源：按 [`CONTRIBUTING.md`](../../CONTRIBUTING.md) 开 issue 或 PR。
