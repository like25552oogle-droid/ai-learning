# 额外学习资源

> 资源不在多，而在“能跟下去”。建议每个阶段只选 1 个主教程 + 1 个备用，不要同时开三个。  
> 标注 **⭐ 必看** 的为强烈推荐，**🆕** 为 2025–2026 年新增/更新的资源。

---

## 综合路线图仓库

- [ ] **⭐ [mlabonne/llm-course](https://github.com/mlabonne/llm-course)** 🆕 — 当前最系统的免费 LLM 路线，分 **LLM Scientist**（架构、预训练、SFT、对齐、量化、评估）和 **LLM Engineer**（RAG、Agent、推理优化、部署、安全）双路径，附 23 个可直接跑的 Colab Notebook，大量章节在消费级 GPU 甚至免费 Colab 上可运行[reference:2]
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
- [ ] [Kaggle](https://www.kaggle.com/) — 数据集 + 竞赛 + 免费 Notebook 环境，阶段 4 做 Titanic/房价预测时直接使用
- [ ] [Hugging Face](https://huggingface.co/) — 模型、数据集、Spaces，阶段 6 的模型和 Demo 部署都离不开

---

## LLM 与生成式 AI（阶段 6 核心）

### 系统课程

- [ ] **⭐ Hugging Face LLM Course** 🆕 — 行业标准工具链教程，覆盖 Transformers、Datasets、Tokenizers、微调、演示部署，免费且提供证书[reference:3]
- [ ] **⭐ [mlabonne/llm-course](https://github.com/mlabonne/llm-course)** — 同上，强烈建议作为阶段 6 的主线，按“Scientist”或“Engineer”任选一条深入[reference:4]

### RAG 专项

- [ ] **[mohd-faizy/Advanced-RAG-Systems](https://github.com/mohd-faizy/Advanced-RAG-Systems)** 🆕 — 免费优先的 RAG 实战课程，从基础检索一路做到高级检索（压缩、多查询、重排）、RAG Fusion/HyDE/CRAG/Self-RAG、LangGraph Agentic RAG，以及 **RAGAS 评估**，默认用 Groq + 本地 embedding + Chroma，不需要付费 OpenAI Key
- [ ] 最小 RAG 实操参考：用 `sentence-transformers` + Chroma 先跑通“读 Markdown → 切分 → 检索 → 回答带来源”的 30 行版本，再考虑进阶

### Agent 开发

- [ ] **LangGraph 官方文档 / Tutorial** 🆕 — 理解图结构、状态管理、工具调用和条件路由，是当前 Agent 编排的主流框架[reference:6]
- [ ] [AgentLearn](https://github.com/.../AgentLearn)（按需搜索最新地址） 🆕 — 基于 LangChain + LangGraph 的中文 Agent 教程项目，配套 Python 包和 12+ 实战，适合跟着敲

### 微调

- [ ] **LoRA / QLoRA 入门**：先看一篇完整的“数据准备 → 训练 → 评估 → 部署”中文实操教程，再用 `trl` + `transformers` 或 `LLaMA-Factory` 跑通一个小模型微调
- [ ] [LLaMA-Factory](https://github.com/hiyouga/LLaMA-Factory) 🆕 — 通过 YAML/CLI 或网页 UI 微调 100+ LLM 和视觉语言模型，适合不想手写训练循环的学习者[reference:7]

---

## 评估与可靠性（容易被忽略，但面试常考）

- [ ] **[DeEval](https://github.com/confident-ai/deepeval)** 🆕 — “LLM 应用的 pytest”，把评测写成单元测试，内置约 60 种指标（通用相关性/幻觉/偏见、RAG 忠实度/上下文精确率召回率、Agent 任务完成度/工具调用正确性），Apache-2.0，本地使用无需登录[reference:8]
- [ ] **RAGAS** — RAG 专项评估指标（faithfulness、answer relevancy、context precision/recall），与 Advanced-RAG-Systems 课程配套使用
- [ ] [Promptfoo](https://github.com/promptfoo/promptfoo) / [LangSmith](https://smith.langchain.com/) — 前者适合命令行驱动的 Prompt/Agent 评测，后者适合需要 trace 和可观测性的场景[reference:10]

> 最小行动：在你的 RAG 项目里准备 10–20 个测试问题，用 DeEval 或 RAGAS 跑一遍，把“检索质量如何影响生成质量”写进 README。

---

## MLOps 与部署（阶段 7 及提前意识）

- [ ] **[MLOps Zoomcamp](https://github.com/DataTalksClub/mlops-zoomcamp)** 🆕 — DataTalks.Club 的免费、动手、项目制课程，覆盖实验追踪 → 编排 → 部署 → 监控全链路
- [ ] **[Made With ML](https://madewithml.com/)** — Goku Mohandas 的 production ML + MLOps 内容，代码和设计思路并重
- [ ] [harish303118/MLOps-Engineering-with-Roadmap-and-Free-Learning-Resources](https://github.com/harish303118/MLOps-Engineering-with-Roadmap-and-Free-Learning-Resources) 🆕 — 2026 版 MLOps 工程师路线图，100% 免费视频 + 官方文档合集
- [ ] 部署最小路径：**Gradio**（阶段 5/6 做 Demo）→ **FastAPI + Docker**（阶段 7 做 API 服务）

---

## 中文友好资源

- [ ] **⭐ [Datawhale Diy-LLM](https://github.com/datawhalechina/diy-llm)** 🆕 — 斯坦福 CS336 的中文本土化实现，定位“LLM 炼丹工坊”，16 章硬核理论 + 6 个渐进代码作业，代码驱动、每行讲思考过程，并针对国内环境使用 Qwen/DeepSeek 案例
- [ ] **Datawhale self-llm / llm-cookbook** 🆕 — 面向开发者的 LLM 入门教程，吴恩达大模型系列课程的中文翻译与复现，按必修/选修分级排序，仅需 Python 基础即可从 0 构建大语言模型
- [ ] 吴恩达机器学习 / 深度学习课程（B站有中文字幕） — 经典中的经典，阶段 2–5 的理论补充
- [ ] 李宏毅机器学习（B站） — 适合中文语境下建立直觉，尤其生成式 AI 相关章节

---

## 工具推荐

- [ ] 本地跑大模型：**Ollama** — 阶段 6 不想依赖 API 时，用一条命令拉模型本地推理
- [ ] 版本控制：**Git + GitHub** — 从阶段 1 就开始用，每个项目一个仓库
- [ ] 笔记：**Obsidian** 或本仓库 Markdown — 建议每学完一个概念写 3 行自己的话，而不是只收藏链接
- [ ] 实验追踪（阶段 7 可选）：**MLflow** / **Weights & Biases** — MLOps Zoomcamp 中会用到[reference:16]
- [ ] Notebook 环境：**Jupyter** / **VS Code + Jupyter 扩展** — 比一直用 Colab 更可控

---

## 如何使用这份清单

1. **不要从头买到尾**：每个分类选 1 个主资源，学完再换。
2. **先跑通，再理解**：尤其是 RAG、Agent、微调，先跟着教程做出可运行结果，再回头补原理。
3. **评估不是可选项**：阶段 6 的每个 LLM 项目，至少用 DeEval / RAGAS 跑一次量化评估。
4. **中文资源优先用于入门**：Datawhale 和吴恩达中文课程能降低起步门槛，但阶段 6 之后建议逐步接触英文官方文档和论文。
5. **链接会失效**：发现 404 或内容过时，提 Issue 注明文件和大致位置。