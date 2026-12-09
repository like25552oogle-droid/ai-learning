# 项目库（20 个项目卡）

项目是验收载体，不是教程。每个项目 3–10 小时，先做出“最小可交付”，跑通验收再加功能；卡住超过 90 分钟就记录并跳过。不必都做：每阶段做标“必做”的，选做按岗位需要补。代码一个项目一个目录，每个目录有 README、运行命令和结果文件；阶段说明见 [`docs/stages/07-advanced.md`](docs/stages/07-advanced.md)，资源见 [`docs/reference/resources.md`](docs/reference/resources.md)。

## 索引

| ID | 名称 | 阶段 | 工时 | 难度 | 一句话验收 |
|---|---|---|---|---|---|
| P1-1 | 成绩管理 CLI | 1 | 5h | 入门 | 一条命令输出排名与统计，5 类坏输入有中文报错 |
| P1-2 | 脏 CSV 清洗与报表 | 1 | 9h | 基础 | 清洗后缺失率 0，两次运行输出 sha256 相同 |
| P1-3 | SQLite 三表查询（选做） | 1 | 6h | 基础 | 3 条 JOIN 与手算一致，索引后查询耗时降 50% |
| P2-1 | 手写两层网络 + 数值梯度检查 | 2 | 8h | 中等 | 梯度相对误差 < 1e-6，XOR 准确率 100% |
| P2-2 | PCA 从零实现（选做） | 2 | 6h | 中等 | 解释方差比与 sklearn 误差 < 1e-6 |
| P3-1 | 真实脏数据 EDA 报告 | 3 | 9h | 基础 | 5 个问题各有一图一数，一条命令可重跑 |
| P3-2 | A/B 与置信区间小实验 | 3 | 8h | 中等 | 给出 +1pp 所需样本量，模拟 power 在 0.75–0.85 |
| P4-1 | 端到端表格 ML | 4 | 10h | 中等 | 校准后 Brier ≤ 0.16，阈值下 recall ≥ 0.75 |
| P4-2 | 模型对比实验台（选做） | 4 | 10h | 中等 | 5 模型 × 3 折结果表，单条实验可复现 |
| P5-1 | micrograd 风格 MLP → PyTorch 复现 | 5 | 10h | 较难 | 与 PyTorch 同配置 loss 差 < 1e-3 |
| P5-2 | CIFAR-10 子集 CNN + Gradio | 5 | 10h | 中等 | 子集准确率 ≥ 70%，上传图片返回 top-3 |
| P5-3 | GPT 复现（选做，归 6A） | 5/6A | 10h | 较难 | 与 nanoGPT 同配置 val loss 差 < 0.05 |
| P6-1 | 从零最小 GPT | 6A | 10h | 较难 | 参数量 ≤ 1M，val loss ≤ 1.6，样本可读 |
| P6-2 | RAG + 20 题评估 | 6B | 10h | 中等 | 20 题正确 ≥ 16，引用正确 ≥ 16，拒答 ≥ 3 |
| P6-3 | Agent + MCP 最小服务 | 6B | 10h | 中等 | 10 个任务完成 ≥ 7，超时可恢复 |
| P6-4 | QLoRA 微调（选做） | 6B | 10h | 较难 | 测试集指标 +10pp，通用能力降 ≤ 3pp |
| P6-5 | 多模态 API 评测（选做） | 6B | 8h | 基础 | 100 次调用 JSON 合规率 ≥ 90% |
| P7-1 | 服务化（Docker+FastAPI+鉴权+监控） | 7 | 10h | 较难 | 200/401/422/429 全对；注入超时与依赖 500 后 5 秒内返回 5xx |
| P7-2 | 推理优化对比（选做） | 7 | 6h | 中等 | 并发 8 时吞吐 ≥ 2×，质量分降 ≤ 0.5 |
| P7-3 | 作品集首页 + 决策日志 | 7 | 6h | 基础 | 3 个链接可打开，陌生人 10 分钟跑通 |

合计 171 小时：必做 115 小时，选做 56 小时。S1 为 20h（5 周），S7 为 22h（6 周），与阶段时长匹配。

### P1-1 成绩管理 CLI
**目标**：用标准库写可重复运行的命令行工具，练函数拆分、文件读写与异常处理。
**输入与数据**：自造 `roster.csv`（学号、姓名、班级）与 `scores.csv`（学号、科目、分数），≥ 30 行，故意留 3 行缺考、2 行分数为 `-1`。
**步骤**：
1. 用 `argparse` 定义 `--roster`、`--scores`、`--subject`、`--top`、`--format`。
2. 读 CSV 并校验学号存在、分数 0–100；缺考记 `None`，非法行写 `errors.log`。
3. 算平均分、中位数、及格率与总分排名，输出前 N 名。
4. 写 6 个 pytest：正常、缺考、非法分数、空文件、学号对不上、top 超界。
**验收（可测）**：`python grades.py --roster roster.csv --scores scores.csv --subject 数学 --top 5` 输出 5 行排名且平均分与手算一致；5 类坏输入返回非 0 退出码与一行中文错误、不抛 traceback；`pytest -q` ≥ 6 全过。
**常见坑**：`float("")` 崩溃；把缺考当 0 分拉低平均；Excel 存的 GBK 编码读成乱码。
**延伸（选做）**：加 `--db scores.db` 写入 SQLite；加 `--report` 生成 Markdown 表格。

### P1-2 脏 CSV 清洗与报表
**目标**：面向真实脏数据，产出可复现的清洗脚本和一页有结论的报告，而不是在 notebook 里手改。
**输入与数据**：Kaggle Titanic 训练集（CSV 镜像）https://raw.githubusercontent.com/datasciencedojo/datasets/master/titanic.csv ，记录下载日期与行数。
**步骤**：
1. 写 `profile.py`：输出每列缺失率、唯一值数、类型、3 个样例。
2. 定规则：缺失（中位数/众数/“未知”）、重复行、异常值（年龄 > 100、票价 < 0）、类别拼写统一。
3. 写 `clean.py`：原始文件进，`clean.csv` 与 `cleaning_log.json`（每步删/改行数）出。
4. 画 3 张图：缺失率热力图、清洗前后分布对比、目标率分组柱状图。
**验收（可测）**：`python clean.py raw.csv out/` 后 `out/clean.csv` 缺失率为 0，行数 = 原始 − 删除行且与日志一致；两次运行 `sha256sum` 相同；`report.md` ≥ 500 字，含 3 图与 1 段局限。
**常见坑**：先画图再清洗；把缺失填 0；规则只存在 notebook 里，换数据就重来。
**延伸（选做）**：用 `pandera` 写 5 条数据校验并接进 CI。

### P1-3 SQLite 三表查询（选做）
**目标**：会建表、会 JOIN、会用 `EXPLAIN QUERY PLAN` 判断索引是否生效。
**输入与数据**：自造三表 `students(id,name,class)`、`courses(id,title,credits)`、`enrollments(student_id,course_id,score)`，用脚本生成 ≥ 1000 行。
**步骤**：
1. 建表并加 FK 与 `CHECK(score BETWEEN 0 AND 100)`，开 `PRAGMA foreign_keys=ON`。
2. 写 3 条查询：每课平均分与人数；每生加权 GPA；从未选课的学生。
3. 对 `enrollments(course_id)` 建索引，前后各跑一次 `EXPLAIN QUERY PLAN` 与计时。
4. 用 Python `sqlite3` 包一层 `query.py`，全部参数化查询。
**验收（可测）**：3 条查询与手写 Python 循环结果一致；建索引后计划从 `SCAN` 变 `SEARCH`，1000 行下耗时降 ≥ 50%；`query.py --course 3` 输出人数、均分、最高分。
**常见坑**：`SELECT *` 后在 Python 里筛；忘开外键；把输入拼进 SQL。
**延伸（选做）**：用窗口函数算每班前 3 名；用 DuckDB 直接读 CSV 对比写法。

### P2-1 手写两层网络 + 数值梯度检查
**目标**：不用框架手写前向/反向，并用数值梯度证明反向传播写对了。
**输入与数据**：自造二维 XOR（4 条）与 `sklearn.datasets.make_moons(noise=0.2)` 300 条，固定 seed。
**步骤**：
1. 实现 `Linear`、`ReLU`、`Sigmoid`、`BCE` 的前向与反向。
2. 写 `numeric_grad`：`(f(x+h)-f(x-h))/(2h)`，`h=1e-5`。
3. 对比解析梯度与数值梯度的相对误差。
4. 训练 XOR（2-4-1，lr=0.1，1000 步）与 moons，画决策边界。
**验收（可测）**：所有参数相对误差 < 1e-6；XOR 4 条全对、loss < 0.01；moons 测试准确率 ≥ 95%，`boundary.png` 已保存。
**常见坑**：`h` 取 1e-2 太大、1e-8 太小；忘除 batch size；ReLU 在 0 处导数不固定。
**延伸（选做）**：加 Adam 对比收敛步数；把 `h` 从 1e-2 扫到 1e-8 画误差 U 形曲线。

### P2-2 PCA 从零实现（选做）
**目标**：用特征分解和 SVD 各实现一次 PCA，理解中心化与解释方差。
**输入与数据**：`sklearn.datasets.load_iris` https://scikit-learn.org/stable/modules/generated/sklearn.datasets.load_iris.html 或自造 3 维高斯数据 500 条。
**步骤**：
1. 中心化，算协方差矩阵，`np.linalg.eigh` 求特征值与向量。
2. 按特征值降序取前 k 个投影。
3. 用 SVD 再实现一遍并对齐结果。
4. 与 `sklearn.decomposition.PCA` 比解释方差比，画 2D 散点与累计曲线。
**验收（可测）**：前 2 个解释方差比与 sklearn 误差 < 1e-6；两种实现投影差 < 1e-8（允许符号翻转）；`pca.py --k 2` 输出方差比与重构误差。
**常见坑**：忘中心化；`eigh` 顺序不是降序；符号不唯一却硬比数值。
**延伸（选做）**：加白化；在 MNIST 子集上 PCA 到 50 维再分类，比准确率与耗时。

### P3-1 真实脏数据 EDA 报告
**目标**：把“画几张图”变成“回答 5 个具体问题”的分析报告。
**输入与数据**：UCI Online Retail https://archive.ics.uci.edu/dataset/352/online+retail ，记录行数与下载日期。
**步骤**：
1. 先写 5 个问题（退款占比、客单价长尾、退货率最高的国家等）。
2. 做质量检查：缺失、重复、负数量、时间范围。
3. 每个问题一图加一句结论；长尾用对数轴或分位数。
4. 写 `report.md`：问题、方法、图、结论、局限。
**验收（可测）**：5 个问题都有图、结论和数字；至少 1 个结论与直觉相反并解释原因；`make_report.py` 一条命令重跑全部图表。
**常见坑**：一上来画 20 张图没结论；负数量直接删不解释；用均值描述长尾。
**延伸（选做）**：加一节“要做预测，标签怎么定义”，比较 2 种定义。

### P3-2 A/B 与置信区间小实验
**目标**：会算样本量、会解释置信区间，知道 p 值不代表效果大小。
**输入与数据**：自造模拟（基线转化率 10%，实验组 +1pp，二项分布），参考样本量计算器 https://www.evanmiller.org/ab-testing/sample-size.html 。
**步骤**：
1. 按 α=0.05、power=0.8 算每组样本量。
2. 模拟 1000 次实验，每次按 n 采样，算比例差与 95% CI。
3. 统计 CI 不含 0 的比例，应接近 power。
4. 把提升改成 0.5pp 与 2pp，观察样本量与检出率。
**验收（可测）**：+1pp 所需样本量约 1.6 万/组且写出计算；模拟 power 在 0.75–0.85；95% CI 覆盖率在 93%–97%；报告正确解释“不显著 ≠ 无效果”。
**常见坑**：边跑边看反复检验；把 95% CI 说成“95% 概率真值在里面”；忽略多重比较。
**延伸（选做）**：用 bootstrap 算 CI 与正态近似对比；加序贯检验的 alpha spending。

### P4-1 端到端表格 ML
**目标**：完整走一遍划分、训练、校准、选阈值、错误分析，每个决策都有数字。
**输入与数据**：UCI Adult https://archive.ics.uci.edu/dataset/2/adult ，二分类，留 20% 测试集，固定 seed。
**步骤**：
1. 划分 train/valid/test；类别 OneHot、数值标准化，全部进 Pipeline 防泄漏。
2. 训练 LogisticRegression 与 HistGradientBoosting，5 折 CV 选超参。
3. 比较未校准与 `CalibratedClassifierCV` 的 Brier 与可靠性曲线。
4. 以 recall ≥ 0.75 为约束选阈值，报混淆矩阵；抽 10 FP + 10 FN 归类原因。
**验收（可测）**：测试集 ROC-AUC ≥ 0.88；校准后 Brier ≤ 0.16；选定阈值 recall ≥ 0.75；错误分析 ≥ 10 条且每条有原因与可能修法；产出 `model.joblib`、`metrics.json`、`report.md`。
**常见坑**：先标准化再划分；只看训练集指标；校准前选阈值；错误分析写成“模型不够好”。
**延伸（选做）**：加 SHAP 解释 20 个样本；按年份做时间切分验证泛化。

### P4-2 模型对比实验台（选做）
**目标**：同一套切分与指标对比 5 个模型，产出可复现的选型结论。
**输入与数据**：同 P4-1 的 Adult，或 California Housing https://scikit-learn.org/stable/modules/generated/sklearn.datasets.fetch_california_housing.html 。
**步骤**：
1. 写 `run_experiment.py`：模型名、参数、seed 进，一行 JSON 出（指标、耗时、模型大小）。
2. 跑 5 个模型 × 3 折，汇总 `results.csv`。
3. 画学习曲线与耗时对比。
4. 写 `selection.md`：选哪个、为什么、什么条件下换。
**验收（可测）**：`results.csv` ≥ 15 行，含主指标、fit 时间、predict 延迟、模型大小；单模型单 seed 可复现一行；选型结论引用 ≥ 2 个数字。
**常见坑**：不同模型用不同切分；只比准确率不比成本；调参预算不一致。
**延伸（选做）**：加 Optuna 20 次搜索并记录成本；用 MLflow 记录参数与产物。

### P5-1 micrograd 风格 MLP → PyTorch 复现
**目标**：先手写标量自动微分与 MLP，再用 PyTorch 复现同一结构，验证两者一致。
**输入与数据**：`make_moons` 300 条 https://scikit-learn.org/stable/modules/generated/sklearn.datasets.make_moons.html ；或 MNIST 子集 2000 条（`torchvision.datasets.MNIST`）。
**步骤**：
1. 实现 `Value`：`__add__`、`__mul__`、`tanh`、`backward()` 与拓扑排序。
2. 搭 `Neuron`/`Layer`/`MLP`，训练 moons，画决策边界。
3. 用 PyTorch 写同样 2-16-16-1、同初始化、同 lr、同步数训练。
4. 对比两者 loss 曲线与最终参数。
**验收（可测）**：手写版 moons 测试准确率 ≥ 95%；与 PyTorch 最终 loss 差 < 1e-3；`test_value.py` 覆盖加/乘/tanh 反向，梯度检查误差 < 1e-6。
**常见坑**：反向忘记累加（`+=` 写成 `=`）；拓扑排序漏节点；PyTorch 默认初始化与手写不一致。
**延伸（选做）**：加 `exp`/`ReLU`/`mean`；改张量版（NumPy 广播）比速度。

### P5-2 CIFAR-10 子集 CNN + Gradio
**目标**：在小数据上把 CNN 训到可用，做成可交互 demo，并记录训练与推理成本。
**输入与数据**：CIFAR-10 https://www.cs.toronto.edu/~kriz/cifar.html ，10 类各取 1000 张训练、200 张测试（CPU 可跑）。
**步骤**：
1. 数据增强：随机裁剪 + 水平翻转；标准化。
2. 写 3 层卷积 + BN + 池化的 CNN，CrossEntropy + Adam。
3. 跑 3 组超参（lr、通道数、dropout），记录曲线。
4. 保存最佳模型，测单张延迟与大小；Gradio 上传图片返回 top-3。
**验收（可测）**：子集测试准确率 ≥ 70%（CPU 训练 ≤ 30 分钟）；Gradio 对测试图返回 top-3 且第一类正确；README 记录训练时长、模型大小、单张 CPU 延迟。
**常见坑**：推理忘 `model.eval()`；测试集做增强；只报训练准确率。
**延伸（选做）**：加混淆矩阵看最易混两类；导出 ONNX 对比延迟。

### P5-3 GPT 复现（选做，归 6A）
**目标**：按 nanoGPT 结构复现小 GPT，理解 attention、残差、LayerNorm 的位置。
**输入与数据**：tiny shakespeare https://raw.githubusercontent.com/karpathy/char-rnn/master/data/tinyshakespeare/input.txt ，字符级词表。
**步骤**：
1. 实现单头 self-attention，扩成多头，加 causal mask。
2. 搭 Block（LN → Attn → 残差 → LN → MLP → 残差）与 GPT。
3. 训练 block_size=128、4 层、4 头、embed=128，batch=32，2000 步。
4. 与 nanoGPT 同配置比 loss；温度 0.8 与 1.0 各采样 200 token。
**验收（可测）**：val loss ≤ 1.8 且与 nanoGPT 同配置差 < 0.05；采样 200 token 无重复循环；`train.py --max-steps 50` 在 CPU 上 5 分钟内跑完。
**常见坑**：mask 泄漏未来信息（loss 异常低）；忘 `1/sqrt(d)`；LN 位置搞混。
**延伸（选做）**：加 RoPE；换 BPE 分词器对比同参数量 val loss。

### P6-1 从零最小 GPT
**目标**：在 P5-3 基础上补齐训练、评估、采样流程，能解释每个超参的影响。
**输入与数据**：tiny shakespeare，或一本中文公版书自行转 txt 并注明来源与许可。
**步骤**：
1. 数据 90/10 划分，`get_batch` 随机采样。
2. AdamW + warmup 100 步 + cosine 衰减 + 梯度裁剪 1.0。
3. 每 200 步评估 train/val，保存 best。
4. top-k=50、temperature=0.8 采样，与 greedy 对比。
**验收（可测）**：参数量 ≤ 1M，val loss ≤ 1.6，训练 ≤ 2 小时；`python sample.py --prompt "ROMEO:" --tokens 200` 输出可读；报告标出 train/val 分叉步数。
**常见坑**：lr 太大 loss 爆炸；忘切 `train()/eval()`；采样没截断到词表大小。
**延伸（选做）**：加 dropout 对比；换 BPE 分词器同参数量比 loss。

### P6-2 RAG + 20 题评估
**目标**：做带引用、可评估、能拒答的最小 RAG，而不是“能问答就算成功”。
**输入与数据**：本仓库 `docs/stages/` 下 7 个 Markdown 当语料；自造 20 题（10 题可答、5 题跨文档、5 题无答案）。
**步骤**：
1. 按标题层级切 300–500 字，重叠 50 字，记录 chunk_id。
2. 用 `sentence-transformers` 或 API embedding，存 FAISS/Chroma。
3. 检索 top-5 拼 prompt，要求只依据材料、给出引用、无答案说不知道。
4. 逐题评“答案正确/引用正确/拒答”，再对比一次加 BM25 或 rerank 的变化。
**验收（可测）**：20 题答案正确 ≥ 16、引用正确 ≥ 16、5 道无答案题拒答 ≥ 3；p95 端到端 < 3 秒；`eval.csv` 20 行含问题、命中 chunk、答案、三项判定。
**常见坑**：切块太大检索不准；prompt 没要求引用；评估题全是原文句子；把“答得像”当“答得对”。
**延伸（选做）**：加 query rewrite；检索不到先追问；对比 3 种 chunk size。

### P6-3 Agent + MCP 最小服务
**目标**：做能调工具、会失败恢复、可评估的 Agent，并接一个 MCP server。
**输入与数据**：Open-Meteo 免费天气 API https://open-meteo.com/ （无需 key）；MCP 文档 https://modelcontextprotocol.io/ ；自造 10 个任务。
**步骤**：
1. 定义 3 个工具：`get_weather`、`calculator`、`read_file`，各有 JSON Schema。
2. 写循环：tool_call → 执行 → 回填 → 直到 final，最多 6 步。
3. 错误处理：超时重试 1 次、失败降级告知、参数非法返回结构化错误。
4. 接 MCP filesystem server，客户端列出并调用 1 个工具。
**验收（可测）**：10 个任务完成 ≥ 7、工具参数正确率 ≥ 80%；故意超时时 2 步内告知失败；MCP 调用有日志；平均步骤 ≤ 4、p95 < 10 秒；注入用例 ≥ 2 类（检索文档与工具返回各 1），至少拦住 1 类。
**常见坑**：工具返回超长文本撑爆上下文；无最大步数死循环；错误直接抛给模型导致反复重试。
**延伸（选做）**：加 SQLite 跨会话记忆；危险操作执行前确认；对比 2 个模型完成率。

### P6-4 QLoRA 微调（选做）
**目标**：走完数据构建、训练、评估、回归检查，证明微调带来什么、损失什么。
**输入与数据**：Dolly 15k https://huggingface.co/datasets/databricks/databricks-dolly-15k 取 1000 条；基座 Qwen2.5-1.5B-Instruct https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct 。
**步骤**：
1. 转 instruction/input/output，去重，留 100 条测试。
2. 4-bit 加载 + LoRA（r=16、alpha=32，只训 q/k/v/o）。
3. 训 1–2 epoch，存 adapter（< 100MB）。
4. 测试集按格式合规与要点覆盖打分；另取 20 条通用任务做前后对比。
**验收（可测）**：格式合规率提升 ≥ 20pp 或要点覆盖提升 ≥ 10pp；通用任务下降 ≤ 3pp；adapter < 100MB；README 有前后各 3 条输出。
**常见坑**：数据混入测试集；只存 adapter 却不会加载；lr 过大导致复读；不测通用能力退化。
**延伸（选做）**：对比 r=8/16/32 的显存与效果；加 DPO 小实验。

### P6-5 多模态 API 评测（选做）
**目标**：用统一评测集比较 2 个多模态 API 的结构化输出、正确率与成本。
**输入与数据**：COCO 验证集抽 20 张 https://cocodataset.org/ ；自造 10 个问题（描述、计数、OCR、空间关系）。
**步骤**：
1. 定义输出 schema：`{caption, objects[], count, text_in_image}`。
2. 两个 API 各跑 20 图 × 5 问，记录延迟、token、费用。
3. 人工打分：JSON 可解析、计数/OCR 是否正确。
4. 出表：合规率、正确率、p95 延迟、单次成本。
**验收（可测）**：100 次调用 JSON 合规率 ≥ 90%；计数题正确率 ≥ 70%，OCR ≥ 60%；成本表能算出 1 万张图预算。
**常见坑**：只测描述不测结构；图片超限；每问只跑 1 次就当稳定结果。
**延伸（选做）**：加本地 Qwen2-VL-2B 对比；加“不确定”检测。

### P7-1 服务化（Docker+FastAPI+鉴权+监控）
**目标**：把 P4-1 或 P6-2 升级为可交付服务，补齐鉴权、限流、测试、监控、成本账。
**输入与数据**：复用 P4-1 的 `model.joblib` + 200 条测试样本，或 P6-2 的 RAG 链 + 20 题评估集。
**步骤**：
1. FastAPI 暴露 `/health`、`/predict`，Pydantic 校验入参。
2. 加 `X-API-Key` 鉴权与 60/min/key 限流，返回 401/422/429。
3. 结构化日志 + SQLite；Streamlit 面板显示 p50/p95、QPS、错误率。
4. pytest ≥ 8 用例 + `docker run` 集成脚本；镜像非 root、带 `HEALTHCHECK`。
5. 写 `monitoring.md`（3 条触发条件 + 成本账 + 告警），压测 200 条核对面板。
6. 加下游超时与有上限的重试、一个降级开关；部署 v1 与 v2 各一次，演练一条命令回滚。
**验收（可测）**：4 条 curl 分别返回 200/401/422/429；`pytest -q` ≥ 8 全过；镜像 < 1.5GB、冷启动 < 15 秒；面板 p95 与脚本误差 < 5%；`monitoring.md` 有 3 条触发条件与月成本；注入一次超时与一次依赖 500，服务 5 秒内返回结构化 5xx 且日志可追；回滚演练有一次记录。
**常见坑**：每请求 reload 模型；key 写进代码；全局计数限流导致多 key 互相影响；日志缺 request_id。
**延伸（选做）**：部署到 Fly.io/Render 并记录冷启动；GitHub Actions 跑测试与构建。

### P7-2 推理优化对比（选做）
**目标**：用同一批请求量化 vLLM/量化的吞吐与延迟变化，判断是否值得换。
**输入与数据**：P6-2 的 20 条 prompt；Qwen2.5-1.5B-Instruct https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct ；≥ 16GB 显存 GPU 或云按小时。
**步骤**：
1. baseline：HF `generate`，batch 1 与 8，记 tokens/s、TTFT、显存。
2. vLLM OpenAI 兼容 server，同 prompt、同 max_tokens，并发 1 与 8。
3. 跑一轮 AWQ 或 FP8，记录速度与 20 条输出质量分。
4. 出表并写“什么并发下值得换”。
**验收（可测）**：表格 ≥ 3 行 × 4 列（吞吐、p95 TTFT、显存、质量分）；并发 8 时吞吐 ≥ baseline 2 倍；量化后质量分降 ≤ 0.5，否则写明不采用。
**常见坑**：两边 max_tokens 不一致；没 warmup 就测；只测单条不看并发。
**延伸（选做）**：加 SGLang 对比；测 prefix caching 对重复 system prompt 的影响。

### P7-3 作品集首页 + 决策日志
**目标**：整理成招聘方 5 分钟能看懂的材料，并写清关键决策。
**输入与数据**：P7-1 主项目 + P4-1/P6-2 中选 2 个辅助项目；自有 GitHub 仓库。
**步骤**：
1. 首页 README：一句话定位、主项目（架构图 + 3 个数字）、2 个辅助项目、联系方式。
2. 主项目 README：问题、数据、方法、结果、运行命令、局限。
3. 决策日志 1 页：需求 → 2 个候选 → 选择 → 放弃理由 → 重做会改什么。
4. 检查链接与命令，找一个人按 README 实测。
**验收（可测）**：首页 3 个项目链接无 404；`git clone` 后 10 分钟内跑通主项目；决策日志 ≥ 500 字且含 1 个被放弃方案与具体理由；主 README 含 ≥ 3 个数字。
**常见坑**：首页堆 6 个项目但没一个能跑；只有截图没有命令；决策日志写成流水账。
**延伸（选做）**：录 3 分钟讲解；加一页“如果给我 1 万 QPS 会怎么改”。

## 通用规则

- 每个项目一个目录：`projects/P4-1/`，内含 `README.md`、代码、`requirements.txt`、结果文件。
- 先交最小版：能跑通验收的第一条，再加第二条；不要一开始就上完整架构。
- 验收数字写进 README，不写“效果不错”；没有数字的项目不算完成。
- 数据与密钥不进 Git；大数据给下载脚本或链接，不提交 CSV。
- 完成后在 `progress.md` 记一行：项目 ID、日期、验收数字、链接。
- 同一阶段最多同时开 2 个项目；卡住 90 分钟先记录，换项目或降级实现。
