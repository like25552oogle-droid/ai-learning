# 额外学习资源

> 资源不在多，而在“能跟下去”。建议每个阶段只选 1 个主教程 + 1 个备用，不要同时开三个。  
> 标注 **⭐ 必看** 的为强烈推荐，**🆕** 为 2025–2026 年新增/更新的资源。

---

## 综合路线图仓库

- [ ] **⭐ [mlabonne/llm-course](https://github.com/mlabonne/llm-course)** 🆕 — 当前最系统的免费 LLM 路线，分 **LLM Scientist** 和 **LLM Engineer** 双路径，附 23 个可直接跑的 Colab Notebook
- [ ] [ashishps1/learn-ai-engineering](https://github.com/ashishps1/learn-ai-engineering) — AI 工程化视角，偏应用与系统设计
- [ ] [armankhondker/awesome-ai-ml-resources](https://github.com/armankhondker/awesome-ai-ml-resources) — 资源合集，适合按关键词查漏补缺
- [ ] [mrdbourke/machine-learning-roadmap](https://github.com/mrdbourke/machine-learning-roadmap) — 经典 ML 路线图，适合阶段 3–4 参考

---

## 数学可视化

- [ ] 3Blue1Brown《线性代数的本质》（YouTube / B站） — 配合阶段 2 看，建立直觉
- [ ] 3Blue1Brown《微积分的本质》 — 重点看导数、链式法则、梯度相关章节
- [ ] 3Blue1Brown《神经网络系列》 — 阶段 5 前看，理解反向传播和梯度下降的几何意义

> 建议：**每看完一集，用 NumPy 写 10–20 行代码复现里面的一个小概念**，否则容易“看懂了但写不出”。

---

## 实践平台

- [ ] [Google Colab](https://colab.research.google.com/) — 免费 GPU，阶段 1–5 的主力环境
- [ ] [Kaggle](https://www.kaggle.com/) — 数据集 + 竞赛 + 免费 Notebook 环境
- [ ] [Hugging Face](https://huggingface.co/) — 模型、数据集、Spaces，阶段 6 的模型和 Demo 部署都离不开

---

## AI 素养（阶段 1 轻量阅读）

- [ ] **Hugging Face 模型卡（Model Card）** — 任选一个模型，读“局限”和“偏见”部分，理解模型不是万能的
- [ ] **一篇关于幻觉的科普文章** — 理解“模型生成的是概率上合理的文本，不是经过验证的事实”
- [ ] **隐私边界清单** — 自己列一份“不直接粘贴到在线 AI 工具”的数据类型清单

---

## LLM 与生成式 AI（阶段 6 核心）

### 系统课程

- [ ] **⭐ Hugging Face LLM Course** 🆕 — 行业标准工具链教程，覆盖 Transformers、Datasets、Tokenizers、微调、演示部署，免费且提供证书
- [ ] **⭐ [mlabonne/llm-course](https://github.com/mlabonne/llm-course)** — 同上，建议作为阶段 6 的主线，按“Scientist”或“Engineer”任选一条深入

### RAG 专项

- [ ] **[mohd-faizy/Advanced-RAG-Systems](https://github.com/mohd-faizy/Advanced-RAG-Systems)** 🆕 — 免费优先的 RAG 实战课程，从基础检索一路做到高级检索、RAG Fusion/HyDE/CRAG/Self-RAG、LangGraph Agentic RAG，以及 **RAGAS 评估**，默认用 Groq + 本地 embedding + Chroma
- [ ] 最小 RAG 实操参考：用 `sentence-transformers` + Chroma 先跑通“读 Markdown → 切分 → 检索 → 回答带来源”的 30 行版本

### Agent 开发

- [ ] **LangGraph 官方文档 / Tutorial** 🆕 — 理解图结构、状态管理、工具调用和条件路由
- [ ] **⭐ MCP 官方文档 “Build a server” 教程** 🆕 — 跑通一个最小 MCP server，并接入 Claude Desktop / Cursor 等客户端；理解 MCP 作为工具连接标准的定位
- [ ] **[microsoft/ai-agents-for-beginners](https://github.com/microsoft/ai-agents-for-beginners)** 🆕 — 2026 年 7 月仍有更新，覆盖 Agentic RAG、错误处理与工具验证；技术栈绑定较深，作为补充

### Agent 四道关（状态 / 记忆 / 错误恢复 / 上下文工程）

- [ ] **基于 LangGraph + SQLite 的最小记忆实现**（按需搜索最新中文项目） — 重点看“记忆写入”“按需注入”“上下文裁剪”三段代码
- [ ] **错误恢复实践** — 在 Agent 中故意让工具超时或返回错误，观察并处理；可以自己写，不依赖特定教程

### 多模态（轻量选修）

- [ ] **Datawhale start-mllm 基础篇** 🆕 — 中文，从概念、架构到训练和部署，主线是图文输入、文本输出；跑通基础篇 Demo 即可
- [ ] **一个开源 VLM 的模型卡**（Qwen-VL / LLaVA）— 读输入格式、上下文长度和已知局限

### 微调

- [ ] **LoRA / QLoRA 入门**：先看一篇完整的“数据准备 → 训练 → 评估 → 部署”中文实操教程，再用 `trl` + `transformers` 或 `LLaMA-Factory` 跑通一个小模型微调
- [ ] [LLaMA-Factory](https://github.com/hiyouga/LLaMA-Factory) 🆕 — 通过 YAML/CLI 或网页 UI 微调 100+ LLM 和视觉语言模型

---

## 评估与可靠性（容易被忽略，但面试常考）

- [ ] **[DeEval](https://github.com/confident-ai/deepeval)** 🆕 — “LLM 应用的 pytest”，把评测写成单元测试，内置约 60 种指标，Apache-2.0，本地使用无需登录
- [ ] **RAGAS** — RAG 专项评估指标（faithfulness、answer relevancy、context precision/recall）
- [ ] [Promptfoo](https://github.com/promptfoo/promptfoo) / [LangSmith](https://smith.langchain.com/) — 命令行驱动的 Prompt/Agent 评测 / trace 与可观测性

> 最小行动：在你的 RAG 项目里准备 10–20 个测试问题，用 DeEval 或 RAGAS 跑一遍，把“检索质量如何影响生成质量”写进 README。

---

## MLOps 与部署（阶段 7 及提前意识）

- [ ] **[MLOps Zoomcamp](https://github.com/DataTalksClub/mlops-zoomcamp)** 🆕 — DataTalks.Club 的免费、动手、项目制课程，覆盖实验追踪 → 编排 → 部署 → 监控全链路
- [ ] **[Made With ML](https://madewithml.com/)** — Goku Mohandas 的 production ML + MLOps 内容，代码和设计思路并重
- [ ] [harish303118/MLOps-Engineering-with-Roadmap-and-Free-Learning-Resources](https://github.com/harish303118/MLOps-Engineering-with-Roadmap-and-Free-Learning-Resources) 🆕 — 2026 版 MLOps 工程师路线图
- [ ] 部署最小路径：**Gradio**（阶段 5/6 做 Demo）→ **FastAPI + Docker**（阶段 7 做 API 服务）

### 推理优化（阶段 7 可选）

- [ ] **vLLM 官方文档 Quickstart** 🆕 — 跑通一次“同一个模型，vLLM vs HuggingFace”的吞吐对比
- [ ] **SGLang 官方文档**（按需）— 了解结构化生成和高效推理的另一种路径
- [ ] **AWQ / GPTQ 量化科普** — 知道量化在速度与精度之间换什么

---

## 中文友好资源

- [ ] **⭐ [Datawhale Diy-LLM](https://github.com/datawhalechina/diy-llm)** 🆕 — 斯坦福 CS336 的中文本土化实现，16 章硬核理论 + 6 个渐进代码作业
- [ ] **Datawhale self-llm / llm-cookbook** 🆕 — 面向开发者的 LLM 入门教程，按必修/选修分级排序
- [ ] **Datawhale start-mllm** 🆕 — 多模态入门，图文输入、文本输出
- [ ] 吴恩达机器学习 / 深度学习课程（B站有中文字幕） — 经典补充
- [ ] 李宏毅机器学习（B站） — 中文语境下建立直觉

---

## 工具推荐

- [ ] 本地跑大模型：**Ollama** — 一条命令拉模型本地推理
- [ ] 版本控制：**Git + GitHub** — 从阶段 1 就开始用
- [ ] 笔记：**Obsidian** 或本仓库 Markdown — 每学完一个概念写 3 行自己的话
- [ ] 实验追踪（阶段 7 可选）：**MLflow** / **Weights & Biases**
- [ ] Notebook 环境：**Jupyter** / **VS Code + Jupyter 扩展**
- [ ] Agent 工具连接：**MCP 客户端**（Claude Desktop / Cursor 等），阶段 6 跑通最小 server 时使用

---

## 如何使用这份清单

1. **不要从头买到尾**：每个分类选 1 个主资源，学完再换。
2. **先跑通，再理解**：尤其是 RAG、Agent、微调，先跟着教程做出可运行结果，再回头补原理。
3. **评估不是可选项**：阶段 6 的每个 LLM 项目，至少用 DeEval / RAGAS 跑一次量化评估。
4. **MCP 至少跑通一次**：阶段 6 的 Agent 项目建议包含一个最小 MCP server。
5. **中文资源优先用于入门**，但阶段 6 之后建议逐步接触英文官方文档和论文。
6. **链接会失效**：发现 404 或内容过时，提 Issue 注明文件和大致位置。