# 阶段 6：LLM 与生成式 AI（11 周：6A 6 周 + 6B 5 周）

> **定位**：从"会调 API"到"能评估、能定位失败原因"的 LLM 工程。
> **前置**：阶段 5（显式训练循环、CNN、评估纪律）；能独立完成一个带 README 的 Python 项目；能读英文文档。
> **阶段产物**：P6-1 最小 GPT（能生成文本）；P6-2 RAG + 20 题评估集与报告；P6-3 或 P6-4 二选一（Agent + MCP / QLoRA 微调）。

## 0. 怎么用这一阶段

1. **先 6A 后 6B，不并行**：6A 是共同底座（Transformer + RAG + 评估），6B 是二选一的方向深挖；6A 没过关就进 6B，多半是在堆 demo。
2. **一条主线**：Transformer 走 `LLMs-from-scratch`；RAG 与评估走 `llm-zoomcamp` 的 M1、M2、M4。M3 是 Kestra 的工作流编排，按需看，不是多 Agent 课。
3. **评估先行**：先写评估集再写功能；没有评估集的 RAG 或 Agent 不算完成，只能算 demo。
4. **预算与权限**：API 先充 $5、设日上限 $1；凡是能调工具、能写文件的 Agent，先定权限边界再谈能力。
5. **周节奏**：按 [README](../README.md) 的"每周怎么过"执行；状态只写 `progress.md`。

## 1. 学习目标（能验证）

- 能手写 scaled dot-product attention 与 causal mask，多头拼接后用 `nn.MultiheadAttention` 对齐数值（误差 < 1e-5）。
- 能从零写出最小 GPT 并完成文本生成（不要求训练质量），能解释 BPE 与位置编码各自解决什么问题。
- 有一个带来源引用的 RAG，检索与生成分开评估；20 题评估集含 10 个正例、5 个边界、5 个应拒答。
- 能用 RAGAS 或 DeepEval 跑出至少 4 个指标，并写出"哪条失败、失败在检索还是生成"的错误分析。
- 6B 任一方向有闭环：Agent 侧跑通工具与 MCP 并给出任务完成率；微调侧给出微调前后同题对比与通用能力退化检查。
- 工程四点能落到代码里：输出经 JSON schema 或 Pydantic 校验、token 成本有日上限、trace 可回放、工具权限有白名单。

## 2. 时间预算

| 块 | 内容 | 周 | 必做/选做 | 产出 |
|---|---|---|---|---|
| 6A-1 | Transformer 从零：BPE、attention、最小 GPT | 2 | 必做 | P6-1 |
| 6A-2 | RAG 工程：切分、检索、生成与引用 | 3 | 必做 | P6-2 基线版 |
| 6A-3 | 评估集、错误分析与工程四点 | 1 | 必做 | 20 题评估集 + 报告 |
| 6B-A | Agent：工具闭环、四道关、MCP | 5 | 选做（二选一） | P6-3 |
| 6B-B | LoRA / QLoRA 微调 | 5 | 选做（二选一） | P6-4 |

**合计 11 周（6A 6 + 6B 5，含 1 周缓冲摊入 6A-2 与 6B 的机动时间）。精简模式只做 6A 并压到 5 周：Transformer 2 + RAG 2 + 评估 1（RAG 只做基线评估，跳过"有对照的改进"那一轮）。**

**硬件与费用**（先确认再选分支）

| 分支 | 最低硬件 | 费用 | 说明 |
|---|---|---|---|
| 6A | 无 GPU，CPU 即可 | API $1–5 | RAG 与评估主要花 token；embedding 可用小模型本地跑 |
| 6B-A | 无 GPU | API $1–5 | 工具调用按次计费，务必设日上限 |
| 6B-B | 7B 4-bit 需 ≥16GB 显存 | 免费额度或按小时租 | Colab T4 16GB 勉强，要降序列长度与 batch；无 GPU 就只做 6A |

## 3. 学习路径

### 3.1 Transformer 从零（2 周，必做，6A）

**目标**：把"模型看到的不是文字而是 token id"和"attention 在算什么"变成可运行的代码。
**材料**：`LLMs-from-scratch` 的分词、attention、GPT 结构三章；`nn.MultiheadAttention` 官方文档。
**练习**：写 BPE 的最小实现并用它编码一段中文；手写 scaled dot-product attention（causal mask 用上三角 `-inf`）；实现多头与 Transformer Block（残差 + LayerNorm + FFN）；拼出最小 GPT 并在小语料上过拟合一批数据，确认 loss 明显下降；把自己的 attention 与 `nn.MultiheadAttention` 在同一组权重下对比输出。
**过关标准**：能解释 mask 为什么加在 softmax 之前；能说清位置编码缺失时模型会失去什么；对比误差 < 1e-5。

### 3.2 RAG 工程：从最小系统到可评估（3 周，必做，6A）

**目标**：搭出带引用的 RAG，并把检索与生成分开度量。
**材料**：`llm-zoomcamp` M1（Agentic RAG）与 M2（Vector Search）；`RAG_Techniques` 按需查阅。
**练习**：文档切分（固定窗口 + 重叠，再试按标题切）→ embedding → 向量检索 → 拼接上下文 → 生成并附来源；固定生成模型，单独算检索的 recall@k 与命中位置；用 RAGAS 或 DeepEval 跑 faithfulness、answer relevancy、context precision、context recall；准备 10 条问题做第一轮错误分析；再选一个升级（重排、查询改写或混合检索）做前后对照；每轮记录 token 数与费用。
**过关标准**：能指出"检索没找到"与"找到了但生成忽略"两类失败的差别；升级前后同一评估集有可比数字；引用能点回原文片段。

### 3.3 评估集、错误分析与工程四点（1 周，必做，6A）

**目标**：把"感觉能用"换成"有据可查"，并补上四条上线前必做的工程约束。
**材料**：`llm-zoomcamp` M4（Evaluation）；RAGAS / DeepEval 文档；Langfuse 或 LangSmith 免费层文档；Pydantic 文档。
**练习**：建 20 题评估集（10 正例、5 边界、5 应拒答），写清每题期望答案与判定规则；同一批题隔一天再标一次，统计与首次标注的一致率；用 RAGAS 或 DeepEval 出基线报告；给输出加 JSON schema 或 Pydantic 校验，构造 3 个畸形输出验证拦截；接入 trace（Langfuse 或 LangSmith 免费层）并回放一次失败请求；给 API 设日上限并记录当日消耗。
**过关标准**：评估集有判定规则而不是"看着对"；标注一致率能说清分歧在哪；畸形输出被拦下且日志可查；trace 能定位到具体一次调用的输入输出。

### 3.4 6B-A：Agent 与 MCP（5 周，选做，二选一）

**目标**：把工具调用从 demo 推到"失败也能收场"的最小服务。
**材料**：`llm-zoomcamp` M1 的 agentic loop；`ai-agents-for-beginners`（18 课，选读工具调用与错误处理部分）；MCP 官方文档的 "Build a server"。
**练习**：实现工具闭环（定义 → 模型选工具 → 执行 → 结果回填 → 继续或终止），至少 2 个工具；过四道关——状态（长对话裁剪或摘要）、记忆（SQLite 存跨会话关键信息并按需注入）、错误恢复（故意让工具超时或参数错，做重试、降级或明确告知）、上下文工程（选择性保留检索片段、工具结果与摘要）；写一个最小 MCP server 并接入一个客户端；做 10 个任务的任务完成率与平均步骤数评估；写 prompt injection 用例（从检索文档或工具返回里注入指令），给工具加白名单与写操作确认。
**过关标准**：工具失败时不会静默编造结果；注入用例至少拦住一类；任务完成率有数字且失败案例有归因；MCP server 能被客户端列出工具并调用成功。

### 3.5 6B-B：LoRA / QLoRA 微调（5 周，选做，二选一）

**目标**：跑通"数据 → 训练 → 评估 → 对比"的完整闭环，而不是只报一个 loss。
**材料**：`trl` 与 `LLaMA-Factory` 文档；一个 7B 级基座模型卡。
**练习**：构造 300–1000 条 SFT 数据（留 20 条验证），做质量检查（重复、格式、答案长度分布）；QLoRA 4-bit 训练（7B 需 ≥16GB 显存；Colab T4 16GB 勉强，要降序列长度与 batch）；在同一测试集上对比微调前后的输出；在通用任务（如常识问答或写作）上做退化检查；把数据、超参、显存峰值、训练时长写进 README。
**过关标准**：同题对比能举出具体变好与变差的例子；退化检查有前后数字；换一台同规格机器能复现（种子、版本、数据版本都记录）。

## 4. 核心概念速查

| 概念 | 一句话 | 会用在哪 |
|---|---|---|
| token / BPE | 模型处理的是子词 id，中文常被切成多个 token | 3.1 分词、成本估算 |
| causal mask | 上三角置 `-inf` 再 softmax，保证只能看左边 | 3.1 attention |
| 多头注意力 | 多组 Q/K/V 并行，拼接后再投影 | 3.1 与官方实现对照 |
| 位置编码 | 给无序的 attention 注入顺序信息 | 3.1 生成质量 |
| 切分与重叠 | chunk 太大稀释相关性，太小丢上下文 | 3.2 检索 |
| recall@k | 正确片段是否出现在前 k 条，衡量检索而非生成 | 3.2 检索评估 |
| faithfulness | 答案是否只依据检索内容，衡量幻觉 | 3.2、3.3 生成评估 |
| RAGAS / DeepEval | 把上面两类指标跑成报告的库 | 3.2、3.3 |
| 工具调用 | 模型输出结构化调用意图，由宿主执行并回填 | 3.4 Agent |
| MCP | 模型连接外部工具与数据的主流标准之一 | 3.4 最小 server |
| LoRA / QLoRA | 低秩适配 + 4-bit 量化基座，消费级显卡可训 | 3.5 |
| 灾难性遗忘 | 微调后通用能力下降，必须做退化检查 | 3.5 |
| prompt injection | 检索内容或工具返回里藏指令，劫持模型行为 | 3.4 安全 |
| guardrail | 输出 schema 校验、拒答策略、敏感字段过滤 | 3.3 工程四点 |
| trace | 一次请求的完整调用链，用于回放与定位 | 3.3、3.4 |

## 5. 动手项目

- **P6-1（必做，6A-1）**：从零最小 GPT：BPE + 手写 attention + 生成循环，附一段"一开始理解错、后来被代码纠正"的记录。
- **P6-2（必做，6A-2 与 6A-3）**：RAG + 20 题评估：切分、检索、生成、引用，检索与生成分开评，出一份含失败归因的报告。
- **P6-3（6B-A）**：Agent + MCP 最小服务：2 个以上工具、四道关、任务完成率、注入用例。
- **P6-4（6B-B，选做）**：QLoRA 微调：数据构造、训练、同题对比、退化检查。
- **P6-5（选做，6B 之后）**：多模态 API 评测：用 Qwen-VL 或 LLaVA 跑图像描述与视觉问答，写 5 行工程链路差异。
- **P5-3（选做，加深）**：`nn-zero-to-hero` 后三集的 GPT-2 124M 复现，放在 6A 之后做。

项目卡见 [projects.md](../projects.md)；本阶段用到的资源汇总在 [resources.md](../resources.md)。

## 6. 检查清单

- [ ] 手写 attention 与 `nn.MultiheadAttention` 数值对齐，能解释 mask 的位置
- [ ] 最小 GPT 能生成文本；BPE 与位置编码的作用各能用一句话说清
- [ ] RAG 有来源引用，检索 recall@k 与生成 faithfulness 分开有数
- [ ] 20 题评估集（10 正 / 5 边界 / 5 拒答）有判定规则，标注一致率有记录
- [ ] 完成一次有对照的改进，指标变化可复现
- [ ] 输出经 JSON schema 或 Pydantic 校验，畸形输出被拦下
- [ ] token 成本有日上限与当日记录，trace 能回放一次失败请求
- [ ] 6B 方向闭环：Agent 有任务完成率与注入用例，或微调有同题对比与退化检查

## 7. 常见误区

- **把"跑通 RAG demo"当成"掌握 RAG"**：没有评估集就看不出检索是否有效、答案是否忠实。
- **用应用课程替代从零理解**：`generative-ai-for-beginners` 是好的广度入口，但不教你 attention 内部。
- **把 `RAG_Techniques` 当线性课程从头刷**：它是数十个 notebook 的技术目录，按问题查阅才有用。
- **Agent 只做 happy path**：只在工具正常返回时能工作的 Agent，上线后几乎必然失败。
- **把 MCP 当"又一个协议"跳过**：跑通一个最小 server 只要几小时，换到的是工具编排的标准化视角。
- **微调不看数据与退化**："能训"不等于"训得好"，也不等于"通用能力还在"。

## 8. 资源

| 资源 | 类型 | 链接 | 语言 | 费用 | 硬件 | 工作量 | 许可 | 核验 | 用法 |
|---|---|---|---|---|---|---|---|---|---|
| rasbt/LLMs-from-scratch | 教材+代码 | [链接](https://github.com/rasbt/LLMs-from-scratch) | 英 | 免费 | GPU 可选 | 核心章节 30–40h | Apache-2.0 | 2026-12 | 主线 3.1（2026-12 活跃，约 110k stars） |
| DataTalksClub/llm-zoomcamp | 课程 | [链接](https://github.com/DataTalksClub/llm-zoomcamp) | 英 | API $1–5 | 无需 GPU | 10 周课程，选做约 25h | 未声明 | 2026-12 | 主线 3.2–3.3（M1/M2/M4；证书只给直播班） |
| microsoft/ai-agents-for-beginners | 课程 | [链接](https://github.com/microsoft/ai-agents-for-beginners) | 多语 | 免费 | 无需 GPU | 18 课，选读约 12h | MIT | 2026-12 | 6B-A 补充（AutoGen、Semantic Kernel、Foundry） |
| NirDiamant/RAG_Techniques | notebook 合集 | [链接](https://github.com/NirDiamant/RAG_Techniques) | 英 | 免费 | 无需 GPU | 数十个 notebook，按需查阅 | NOASSERTION | 2026-12 | 3.2 技术查阅 |
| MCP 官方文档 | 文档 | [链接](https://modelcontextprotocol.io/) | 英 | 免费 | 无需 GPU | 2–4h | 见站点 | 2026-12 | 3.4 最小 server |
| mlabonne/llm-course | 路线图 | [链接](https://github.com/mlabonne/llm-course) | 英 | 免费 | 无 | 1–2h 浏览 | MIT | 2026-12 | 方向索引（2026-02 更新） |

**中文补充**：Datawhale `diy-llm`（无 license，示例可读，勿直接商用）与 `microsoft/generative-ai-for-beginners`（广度浏览，不替代 3.1 的从零实现）。

**本阶段不推荐**：
- 只教调 API 的"AI 应用速成"课：不碰 attention 与检索评估，6A 会空心化。
- 一键式 RAG / Agent 托管平台当主线：切分、检索、评估都被封装，出问题无法定位。
- `RAG_Techniques` 从头刷到尾：它是目录不是课程，刷完也不等于会选型。