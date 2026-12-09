# 阶段 7：从“能跑通”到“能交付与监控”（6 周 + 持续）

> **定位**：把阶段 4–6 的一个项目升级为可访问、可观测、算得清成本的服务；不学新方向，只补交付缺口。
> **前置**：阶段 4（表格 ML）或阶段 6（RAG/Agent）有一个项目能在本地跑通；会 Git 与基础 Linux 命令。
> **阶段产物**：1 个带 Docker + FastAPI + 鉴权/限流 + 日志/面板的服务；`monitoring.md`（触发条件、成本账、告警）；1 页决策日志；作品集首页。

## 0. 怎么用这一阶段

- 先选一条交付线（第 4 节），选定不换。默认：有 RAG/Agent 选 LLM 线，否则选表格线；按 1–2 周服务、3 周观测、4 周再评估与成本、5 周（选做）优化、6 周作品集推进。
- 所有产出进同一个 Git 仓库；README 必须有“从零跑通”命令，并在干净机器或新容器里验证。
- 只上必需工具：Docker + FastAPI + SQLite + 一个面板；Prometheus/Grafana 满足 3.2 条件再上。
- 开始前记基线：测试指标、单次延迟、模型大小、一次请求费用；没有基线就无法证明升级有效。
- 卡住 90 分钟：记进 `progress.md`，先用最小替代方案推进。路线见 [`../README.md`](../README.md)，前置见 [`./06-llm-genai.md`](./06-llm-genai.md)，资源见 [`../resources.md`](../resources.md)。

## 1. 学习目标（能验证）

1. 一条 `docker run` 启动服务，`/health` 返回 200，`/predict` 返回结构化 JSON。
2. 能说清 401/422/429 各自的触发条件，并有测试覆盖。
3. 面板能看到 p50/p95、QPS、错误率，且与 200 条压测的脚本统计一致。
4. 能写出 3 条可执行的再评估触发条件并接到告警；能算单次请求 token/费用与月成本。
5. （选做）用同一批 20 条 prompt 对比 HF 与 vLLM 的吞吐、TTFT。
6. 陌生人 5 分钟内能按 README 判断你会什么。

## 2. 时间预算

| 块 | 内容 | 周 | 必做/选做 | 产出 |
|---|---|---|---|---|
| 3.1 服务化 | Docker、FastAPI、鉴权、限流、单测 | 2 | 必做 | 镜像 + pytest |
| 3.2 可观测 | L1 日志/SQLite/Streamlit；L2 Prometheus/Grafana | 1.5 | 必做 | 面板 + 3 指标 |
| 3.3 再评估与成本 | 触发条件、token 账、告警 | 1 | 必做 | `monitoring.md` |
| 3.4 推理优化 | vLLM/SGLang、量化、KV cache | 1 | 选做 | 对比表 |
| 3.5 作品集 | 1 主 + 2 辅 + 决策日志 | 0.5 | 必做 | 作品集首页 |
| 3.6 求职层 | 简历、叙事、系统设计 3 题 | 持续 | 选做 | 简历 + 3 段叙事 |

**合计 6 周（必做 5 + 选做 1）+ 持续维护。精简模式只做 3.1（含 L1 日志与鉴权/限流/单测），2 周。**

## 3. 学习路径

### 3.1 服务化：Docker + FastAPI（2 周，必做）

**目标**：把本地模型/检索链变成有边界、有防护、可测试的 HTTP 服务。
**材料**：[FastAPI Tutorial](https://fastapi.tiangolo.com/tutorial/) 的 Dependencies、Middleware、Testing 三节；Docker 的 Dockerfile reference 与 Multi-stage builds；pytest 的 TestClient。
**练习**：
1. `/health` 返回版本与模型状态；`/predict` 用 Pydantic 校验，返回 `{prediction, model_version, latency_ms}`；模型在 lifespan 加载一次。
2. 鉴权 API key（`X-API-Key` 头，环境变量 + `secrets.compare_digest`，缺失/错误 401）；限流 60/min/key（超限 429 + `Retry-After`）。
3. pytest + TestClient 覆盖 200/401/422/429 与 golden case，加 `docker run` 后 curl 的集成脚本；Dockerfile 用 `python:3.11-slim`、非 root、依赖先 COPY、`.dockerignore` 排除数据、`HEALTHCHECK` 打 `/health`。
**过关标准**：README 3 条 curl 返回预期状态码；`pytest -q` ≥ 8 全过；无 key 401、第 61 次/分钟 429；镜像 < 1.5GB、冷启动 < 15 秒。

### 3.2 可观测：先 L1，再决定 L2（1.5 周，必做）

**目标**：能回答“现在健康吗、慢在哪、错了多少”，而不是只看容器活着。
**材料**：FastAPI 中间件；`logging` JSON formatter；Streamlit 的 Connect to data；Prometheus 的 counter/histogram；Grafana 数据源。
**练习**：
1. L1：每请求一行 JSON 日志（ts、request_id、path、status、latency_ms、model_version、input_hash）+ SQLite 表。
2. L1：Streamlit 画 p50/p95、QPS、错误率，顶部显示今日请求数与版本。
3. 用 200 条脚本请求（含 10 条错误）验证面板与手算一致。
4. L2（满足条件才做）：`/metrics` 暴露请求计数、延迟 histogram、错误计数；Grafana 3 面板 + “5 分钟错误率 > 2%”告警。

| 层级 | 组成 | 能回答的问题 | 搭建 |
|---|---|---|---|
| L1 | 日志 + SQLite + Streamlit | 昨天错误率、哪个版本慢、错误集中在哪 | 半天 |
| L2 | Prometheus + Grafana + 告警 | 现在是否越线、要不要叫人、多实例合计 | 2–3 天 |

**什么规模才值得上 L2**：单实例、日请求 < 1 万、自己或小团队看，L1 够；多实例、跨服务聚合、有值班/SLA、给外部客户看，才上 L2。不满足就写“为什么现在不上”。
**过关标准**：面板与脚本统计误差 < 5%；造 10 个 500 后面板错误率上升；若上 L2，`/metrics` 有 3 个指标且告警规则进仓库。

### 3.3 再评估与成本（1 周，必做）

**目标**：把“上线后怎么办”写成规则与账本。
**材料**：Made-With-ML 的 monitoring 章节（当参考，不逐课跑）；所用 LLM API 的 pricing 页。
**练习**：
1. `monitoring.md` 写 3 条触发条件（示例：PSI > 0.2、30 条抽样均分降 > 10%、p95 连续 30 分钟 > 2 秒、schema 变更），各带阈值、频率、动作。
2. 成本账：每次请求输入/输出 token × 单价，算 `$/1k` 与月成本；设 50%/80%/100% 预算告警。
3. `cost_report.py` 读 SQLite 输出按天/模型费用表；用 100 条真实请求对账，误差 < 5%。
**过关标准**：每条触发条件可执行；`cost_report.py --days 7` 与账单误差 < 5%；至少 1 条告警在本地触发过。

### 3.4 推理优化（1 周，选做）

**目标**：知道“能跑”和“跑得可接受”的差别，用数字说话。
**材料**：vLLM Quickstart 与 OpenAI 兼容 server；SGLang 文档（按需）；AWQ 仓库 README。
**练习**：
1. 同模型、同 20 条 prompt，HF `generate` vs vLLM，记 tokens/s、p95 TTFT、显存峰值。
2. 跑一次 AWQ 或 FP8，记速度与 10 条输出质量分（1–5）。
3. 算 KV cache：`2 × layers × kv_heads × head_dim × seq × batch × bytes`，与实测比较。
**过关标准**：表格 ≥ 3 行 × 3 列（吞吐、TTFT、显存）；能解释 batch 变大为何吞吐与 TTFT 同升；量化后质量分降 ≤ 0.5，否则写明不采用。

### 3.5 作品集（0.5 周，必做）

**目标**：让招聘方 5 分钟判断你会什么。
**材料**：参考 3 个你欣赏的 GitHub 项目 README 结构。
**练习**：
1. 首页：一句话定位、1 主（架构图 + 指标）、2 辅（一句话 + 链接）；主 README 写问题、数据、方法、结果数字、运行命令、局限。
2. 决策日志 1 页：需求 → 2 候选 → 选择 → 放弃理由 → 重做会改什么。
**过关标准**：陌生人 10 分钟按 README 跑通；首页 3 链接无 404；决策日志有 1 个被放弃方案与具体理由。

### 3.6 求职层（选做，持续）

**目标**：把项目转成面试可用的材料。
**材料**：目标岗位 JD 10 条；系统设计“需求→估算→组件→取舍”模板。
**练习**：
1. 1 页简历，每个项目 2 行（做了什么 + 数字）。
2. 3 段叙事：背景/约束 → 动作 → 结果 → 复盘。
3. 3 道设计：1k QPS 的 RAG；模型漂移监控；LLM API 成本控制。
**过关标准**：45 分钟模拟面试能答 5 个追问；每道设计 10 分钟内出组件图与 2 个取舍。

## 4. 四条交付线速查（不是四个方向都要做）

| 线 | 最小交付 | 何时选 |
|---|---|---|
| A 表格/经典 ML | 阶段 4 模型 + `/predict` + 特征校验 + 监控 | 没有 GPU、想稳；默认首选 |
| B CV 推理 | 阶段 5 CNN + 图片上传 + 预处理一致性测试 | 阶段 5 做过 CNN，想投 CV 岗 |
| C RAG/LLM 应用 | 阶段 6 RAG + 引用 + 检索/忠实度抽样 + token 账 | 阶段 6 做过 RAG，目标 LLM 应用岗 |
| D Agent/工具服务 | 阶段 6 Agent + 工具超时/重试 + 调用成功率 | 阶段 6 做过 Agent/MCP |

选一条，其余三条只到“知道怎么迁”的程度。RL 方向暂不提供：阶段 1–6 无 RL 前置，选它等于从零开始。

## 5. 动手项目

按顺序做，工时与验收见 [`../projects.md`](../projects.md)：

1. **P7-1 服务化（10h，必做）**：把 P4-1 或 P6-2 升级为 Docker + FastAPI + 鉴权/限流 + 日志/面板；本阶段唯一主交付。
2. **P7-2 推理优化对比（6h，选做）**：LLM 项目做 vLLM/量化对比；非 LLM 项目做 ONNX/线程数对比。
3. **P7-3 作品集首页 + 决策日志（6h，必做）**：1 主 + 2 辅 + 1 页决策日志。

顺序建议：第 1 周跑通 P7-1 接口，第 2 周补鉴权/限流/测试，第 3 周搭 P7-3 骨架，第 4 周再决定要不要做 P7-2。

## 6. 检查清单

**交付**
- [ ] `docker build` + `docker run` 一条命令可复现，README 有 curl 示例。
- [ ] `/health`、`/predict` 有输入校验；401/422/429 有测试。
- [ ] 镜像非 root，依赖锁定，`.dockerignore` 排除数据。
- [ ] 单测 ≥ 8 个且 `pytest -q` 全过；有一个跨容器集成脚本。
- [ ] 鉴权用环境变量，密钥不进 Git；限流生效且阈值写进 README。
- [ ] 成本告警设了阈值，且本地触发过一次。
- [ ] （选做）云基础最小集：对象存储存模型、托管 Postgres 存日志、容器托管跑服务，各做一次并记费用。

**可观测**
- [ ] 面板有 p50/p95、QPS、错误率、模型版本。
- [ ] 200 条压测后面板与脚本误差 < 5%；写清“什么规模值得上 L2”。

**再评估**
- [ ] `monitoring.md` 有 3 条触发条件（阈值 + 频率 + 动作）；成本账能对上账单（误差 < 5%）。

**作品集**
- [ ] 1 主 + 2 辅 + 1 页决策日志；首页 3 个链接可打开，陌生人 10 分钟内按 README 跑通。

## 7. 常见误区

- **先学 Kubernetes/云认证再交付**：本阶段用不到；单容器 + 托管平台足够，有真实多服务需求再学。
- **把监控做成“容器活着”**：健康检查不等于质量正常；延迟、错误率、输入分布、抽样质量至少看两个。
- **只做 happy path**：没有 401/422/429 的服务，公网暴露第一天就会被刷。
- **没有成本上限**：LLM 项目不设日预算，一次循环调用就能烧掉一个月额度。
- **作品集堆 5 个半成品**：1 个能跑、有数字、有决策日志的主项目，强过 5 个 notebook。
- **把 Made-With-ML 当逐课教程从头跑**：最后推送 2026-03-04，更新慢但仓库未归档；当参考架构读。
- **迷信“上线即完成”**：没有再评估触发条件的部署是半成品。

## 8. 资源

| 资源 | 类型 | 链接 | 语言 | 费用 | 硬件 | 工作量 | 许可 | 核验 | 用法 |
|---|---|---|---|---|---|---|---|---|---|
| MLOps Zoomcamp | 课程 | https://github.com/DataTalksClub/mlops-zoomcamp | 英 | 免费 | 笔记本 + 云免费额度 | 6–8 周，每周 6–8h | 仓库无 license 文件，材料许可不明（只学不复制） | 2026-12 | 选读部署与监控模块；2026-12 仍活跃 |
| Made-With-ML | 仓库 | https://github.com/GokuMohandas/Made-With-ML | 英 | 免费 | CPU 可读，跑通需 GPU/云 | 选读 10–15h | MIT | 2026-12 | 读目录、测试、CI、监控设计；更新慢非停更 |
| vLLM 文档 | 文档 | https://docs.vllm.ai/en/stable/ | 英 | 免费 | GPU（≥16GB 显存较稳） | 4–6h | Apache-2.0 | 2026-12 | 长期在线；跑 OpenAI 兼容 server 做吞吐对比 |
| SGLang 文档 | 文档 | https://docs.sglang.ai/ | 英 | 免费 | GPU | 3–5h | Apache-2.0 | 2026-12 | 长期在线；选做，结构化生成/前缀缓存 |
| AWQ | 仓库 | https://github.com/mit-han-lab/llm-awq | 英 | 免费 | 读无需 GPU，跑需 GPU | 2–3h | MIT | 2026-12 | 长期在线；理解 4-bit 权重量化的取舍 |
| learn-ai-engineering | 清单 | https://github.com/ashishps1/learn-ai-engineering | 英 | 免费 | 无 | 1–2h 浏览 | GPL-3.0 | 2026-12 | 只当索引，不当课程；最后推送 2026-02 |

**本阶段不推荐**：Kubernetes/Terraform/云认证系统课（交付一个服务用不到）；从零训练或全参微调大模型（成本与目标不符，要微调走 P6-4 的 QLoRA）；“7 天成为 MLOps 工程师”类营销课（无项目、无评估）；付费可观测平台（L1 用 SQLite + Streamlit 足够）；一上来就上 Prometheus + Grafana + K8s 全家桶（先证明 L1 不够用）。