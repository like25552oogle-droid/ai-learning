# 阶段 6：大模型与生成式 AI——从理解到可评估的工程（8–12 周）

## 学习目标

- **理解 Transformer 的注意力机制，并从零实现一个最小 GPT 类模型**（不是只调用 API）
- 掌握 Prompt Engineering 的**可评估**实践：同一任务对比多种策略，并用指标或人工评分判断优劣
- **能构建一个完整的 RAG 系统，并对其检索质量和生成忠实度做量化评估**
- **理解 Agent 的工具调用、状态管理和失败模式**，而不只是拼一个 demo
- **完成一次 LoRA / QLoRA 微调全流程**，包含数据准备、训练、评估和推理测试
- 能区分“跑通了”和“理解了”：每个子方向都有一个带**评估或错误分析**的交付物

> **本阶段的核心纪律**：LLM 应用最大的陷阱是“看起来能用”。一个 RAG demo 能返回答案，不代表它忠实于检索内容；一个 Agent 能调用工具，不代表它在工具失败时能正确处理。**因此本阶段的每个项目都必须包含一个评估或错误分析环节**，哪怕只是人工检查 10–20 条输出。`llm-zoomcamp` 2026 版已经把 Evaluation 独立为 Module 4，覆盖 search / RAG answer / agent evaluation，这应该是本阶段的默认标准，而不是可选项。

---

## 学习顺序（四块，不是一条直线）

### 第一块：从零理解 Transformer（约 2–3 周，不可跳过）

1. **分词与嵌入**：BPE / tokenizer 的基本直觉，理解“模型看到的不是文字，是 token id”
2. **Self-Attention**：从 scaled dot-product attention 开始，手写 Q / K / V 和掩码，理解“为什么需要 causal mask”
3. **多头注意力与 Transformer Block**：残差连接、LayerNorm、FFN 各自解决什么问题
4. **从零实现一个最小 GPT**：跟随 `LLMs-from-scratch` 的路径，完成文本生成的最小闭环
5. **用 PyTorch `nn.MultiheadAttention` 对照自己的实现**，确认理解一致

> 这一块的目标不是“训出一个能聊天的模型”，而是**当 RAG 或微调出问题时，你知道问题可能出在注意力、位置编码还是数据管道**。如果跳过这一块，后续所有“调参”都会变成盲试。

### 第二块：RAG 工程——从最小系统到可评估（约 2–3 周）

6. **最小 RAG**：文档切分 → embedding → 向量检索 → 拼接上下文 → 生成回答，附来源引用
7. **检索质量诊断**：固定生成模型，单独评估检索的 recall / precision；如果检索不到正确段落，生成再好也没用
8. **生成忠实度评估**：用 **RAGAS** 或 **DeepEval** 的 faithfulness / answer relevancy / context precision / context recall 指标，量化“答案是否忠实于检索内容”[reference:6]
9. **错误分析**：准备 10–20 个测试问题，逐条检查失败原因是“检索错了”“检索对了但生成忽略了”还是“问题本身模糊”
10. **一次有对照的改进**：选一个升级（混合检索、重排、查询改写或分块策略），用同一套评估集对比改进前后的指标变化

> **区分“跑通”和“理解”的关键就在第 8–10 步**。一个没有评估集的 RAG 项目，无法判断升级是否真的有效。`RAG_Techniques` 包含 DeepEval、GroUSE 和端到端评估 notebook，适合作为**技术查阅目录**使用，但不要把它当成线性课程——它的定位是“广度覆盖 42 种技术”，而非“告诉你何时该用哪种”[reference:7]。

### 第三块：Agent——工具调用、状态与失败模式（约 1.5–2 周）

11. **Agent 的最小闭环**：工具定义 → 模型决定调用 → 执行工具 → 把结果送回模型 → 继续或终止
12. **状态管理**：多轮对话中如何保留上下文，以及为什么“把全部历史塞进 prompt”在长对话中会失效
13. **失败模式**：工具参数错误、工具超时、模型在失败后不重试、模型调用了不该调用的工具——每一种都要能识别并处理
14. **Agent 评估基础**：任务完成率、工具调用正确率、平均步骤数；不要求复杂框架，但要有一个可重复的评估集

> `llm-zoomcamp` 2026 的 Module 1 是 **Agentic RAG**，把 RAG 和函数调用、agentic loop 放在一起教，Module 3 进一步覆盖多 Agent 和 production considerations。这是目前最贴近“工程化 RAG + Agent”的免费主线。`microsoft/ai-agents-for-beginners` 2026 年 7 月仍有更新，使用 Microsoft Agent Framework，适合作为**补充**，但它的技术栈绑定较深，不建议作为零基础主线[reference:9]。

### 第四块：微调与全流程评估（约 2–3 周）

15. **LoRA / QLoRA 的直觉**：低秩适配在做什么，为什么在消费级 GPU 上可行
16. **数据准备**：SFT 格式、数据质量检查、训练/验证拆分——**微调项目的成败大概率由数据决定，而不是超参数**
17. **训练与评估**：用 `trl` + `transformers` 或 LLaMA-Factory 跑通训练；评估要同时看**任务能力是否提升**和**通用能力是否退化**（灾难性遗忘检查）[reference:10]
18. **推理测试与对比**：在相同测试集上对比微调前后的输出，用具体例子说明变化，而不是只报 loss

> 微调不是“必须做”的，但如果你要做，就必须完成从数据到评估的完整闭环。2026 年的中文教程中普遍强调“数据准备 → 训练 → 评估 → 部署”全流程，以及“通用能力不退化 + 任务能力提升”双轨评测，这个标准应该直接拿来用[reference:11]。

---

## 推荐资源（按定位分层，不要平行堆叠）

### 从零理解 Transformer（主线 A，不可跳过）

- [ ] **⭐ [rasbt/LLMs-from-scratch](https://github.com/rasbt/LLMs-from-scratch)** — Sebastian Raschka 的官方代码仓库，用 PyTorch 从零实现一个类 GPT 模型：文本分词 → 注意力 → GPT 架构 → 预训练 → 分类微调 → 指令微调。2026 年 9 月复核仍开源可用，社区约 105k stars。**这是本阶段“理解 Transformer 内部”的唯一主线**，不要用应用开发课程替代它[reference:12]。

### RAG + Agent 工程与评估（主线 B，选一个系统课程）

- [ ] **⭐ [DataTalksClub/llm-zoomcamp](https://github.com/DataTalksClub/llm-zoomcamp)** — 2026 版课程结构已经围绕工程闭环重构：Module 1 Agentic RAG（RAG + 函数调用 + agentic loop），Module 2 Vector Search，Module 3 Orchestration，**Module 4 Evaluation（search / RAG answer / agent evaluation）**，Module 5 Monitoring。不需要 GPU，普通笔记本 + 少量 API 费用即可完成。**这是本阶段最推荐的 RAG + Agent 系统主线**，因为它把评估和监控放进了主流程，而不是当作附录。

### 技术查阅与广度（按需，不作为线性课程）

- [ ] **[NirDiamant/RAG_Techniques](https://github.com/NirDiamant/RAG_Techniques)** — 42 个可运行 Jupyter notebook，覆盖从基础检索到 Self-RAG / Corrective RAG / Graph RAG 的技术阶梯，包含 DeepEval、GroUSE 和端到端评估。**定位是“RAG 技术目录”**：遇到具体问题时查阅对应 notebook，而不是从头读到尾。注意它的示例默认使用 OpenAI embeddings，需要 API key；且它“广度优先”，不提供技术选择的严格对比，评估环节需要你自己补上[reference:14]。
- [ ] **[microsoft/generative-ai-for-beginners](https://github.com/microsoft/generative-ai-for-beginners)** — 21 课，多语言支持，覆盖生成式 AI 应用开发的基础主题。**定位是“广度浏览”**，适合在主线之外查漏，但不适合作为“从零理解 Transformer”或“系统掌握 RAG 工程”的主线[reference:15]。
- [ ] **[mlabonne/llm-course](https://github.com/mlabonne/llm-course)** — 仍然是最好的免费 LLM **路线图**，分 LLM Fundamentals（可选）、LLM Scientist、LLM Engineer 三轨，涵盖评估、量化、模型合并等。最后推送为 2026 年 2 月，适合作为**方向索引**，而不是逐课教程；如果你需要“下一步该学什么”的指引，看它；如果需要 hands-on 的工程闭环，用 llm-zoomcamp[reference:16]。

### 微调（按需，选一个完整教程）

- [ ] **LoRA / QLoRA 全流程中文教程（2026）** — 选择一篇覆盖“数据准备 → 训练 → 评估 → 部署”的教程，重点确认它包含**通用能力退化检查**。工具链推荐 `trl` + `transformers` 或 LLaMA-Factory；如果显存有限，QLoRA + 梯度累积是标准路径[reference:17]。

### Agent 补充（按需）

- [ ] **[microsoft/ai-agents-for-beginners](https://github.com/microsoft/ai-agents-for-beginners)** — 2026 年 7 月仍有发布，使用 Microsoft Agent Framework，覆盖 Agentic RAG、错误处理与工具验证。**适合作为 llm-zoomcamp 之外的补充**，但技术栈绑定较深，不要作为零基础主线[reference:18]。

---

## 本阶段检查清单

### 从零理解（不可跳过）

- [ ] 能手写 scaled dot-product attention，并解释 causal mask 的作用
- [ ] 能从零实现一个最小 GPT 类模型并完成文本生成（不需要训练到高质量，能跑通即可）
- [ ] 能用 PyTorch `nn.MultiheadAttention` 对照自己的实现，确认理解一致

### RAG 工程与评估（核心交付）

- [ ] 有一个完整的 RAG 项目，包含：切分 → 检索 → 生成 → 来源引用
- [ ] **有一个固定的评估集（10–20 个测试问题）**，并用 RAGAS 或 DeepEval 跑过至少一次量化评估
- [ ] 能逐条分析失败原因：检索失败、生成忽略上下文、问题模糊，各举至少一个例子
- [ ] 完成一次有对照的改进，并用同一评估集说明指标变化（不是“感觉更好了”）

### Agent 工程

- [ ] 有一个能跑通工具调用闭环的 Agent，包含至少 2 个工具
- [ ] 能识别并处理至少一种工具失败模式（参数错误、超时或拒绝调用）
- [ ] 有一个简单的 Agent 评估集，记录任务完成率或工具调用正确率

### 微调（如果选择做）

- [ ] 完成一次 LoRA / QLoRA 微调，数据准备、训练、推理测试全流程可复现
- [ ] 在相同测试集上对比微调前后输出，并用具体例子说明变化
- [ ] 检查了通用能力是否退化（至少在一个通用任务上做前后对比）

### 综合

- [ ] 本阶段至少有一个项目包含“评估或错误分析”章节，且数据/结论可复现
- [ ] 能用 3 分钟讲清楚：你的 RAG/Agent 在什么情况下会失败，你如何发现，如何改进

---

## 建议练习

### 必做（按顺序）

- [ ] **从零实现最小 GPT**（跟随 `LLMs-from-scratch` 的核心章节）：完成注意力、Transformer Block 和文本生成的最小闭环。产出：可运行 Notebook + 一段“我一开始理解错、后来通过代码纠正”的记录。
- [ ] **可评估的 RAG 项目**：搭建最小 RAG，准备 10–20 个测试问题，用 RAGAS / DeepEval 做一次基线评估，然后选一个改进（重排或查询改写）再做一次评估，对比指标。产出：代码 + 评估报告 + 失败案例分析。
- [ ] **Agent 最小闭环 + 失败处理**：用 llm-zoomcamp 的 Agentic RAG 路径或 LangGraph 构建一个带工具调用的 Agent，故意让一个工具失败，观察并处理。产出：代码 + 失败模式记录。

### 选做

- [ ] 用 `RAG_Techniques` 中的 2–3 个进阶技术（如混合检索、Self-RAG）在同一个评估集上做对比，记录哪些升级在你的场景中真正有效、哪些没有。
- [ ] 完成一次 LoRA 微调，并写一份“数据质量比超参数更重要”的简短复盘。

> **判断是否可以进入下一阶段**：不要求你成为 LLM 训练专家。只要能**从零解释注意力机制**、**对自己的 RAG/Agent 做过一次量化评估和错误分析**、并且有一个可复现的交付物，就可以继续。**“能评估”比“能跑通”高一个维度。**

---

## 常见误区

- **把“跑通 RAG demo”当成“掌握 RAG”**：没有评估集的 RAG 项目无法判断检索是否有效、生成是否忠实。这是本阶段最普遍也最致命的误区。
- **用应用开发课程替代从零理解**：`generative-ai-for-beginners` 是好的广度入口，但它不会让你真正理解 attention 和 Transformer 内部。跳过 `LLMs-from-scratch` 会在后续调试中付出代价。
- **把 `RAG_Techniques` 当线性课程从头读**：它是 42 个技术的查阅目录，不是循序渐进的教程；按问题查，而不是按顺序刷。
- **Agent 只做 happy path**：一个只在工具正常返回时能工作的 Agent，在生产中几乎必然失败。必须故意测试工具失败、参数错误和模型拒绝调用的情况。
- **微调不看数据质量**：LoRA/QLoRA 的门槛已经很低，但“能训”不等于“训得好”。数据准备和评估集的重要性高于超参数调优。
- **评估只用“感觉”**：LLM 项目的评估可以很简单（人工看 10–20 条输出并分类），但不能没有。没有评估的改进只是猜测。