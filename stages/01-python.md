# 阶段 1：Python 编程基础与数据素养（5 周）

> **定位**：从"能看懂代码"走到"能把一份脏数据变成可复现的小工具"。
> **前置**：无。会开机、会复制粘贴命令即可；环境在 3.1 一次装好。
> **阶段产物**：`data-tool/` 仓库，含 P1-1 成绩管理 CLI、P1-2 脏 CSV 清洗报表，以及一个能跑 5 条查询的 SQLite 三表库。

## 0. 怎么用这一阶段

1. **每个技能只开一条主线**：Python 走官方教程中文版，pandas 走官方 "10 minutes to pandas"，SQL 走 SQLBolt。练习站只留 Kaggle Learn 一个，其余资源进"字典区"，报错时再查。
2. **每天碰一次真实数据**：每学一个语法点，当天用 10–20 行代码处理一份真实 CSV（10 行也算）。不要"先学完语法再碰数据"。
3. **周节奏照 [README](../README.md) 第 2 节**：周一写 3 条验收标准，周五把代码整理成可重跑脚本 + README，周日写 3 行复盘。
4. **卡住 90 分钟就记下跳过**：把问题和试过的两条路写进 `notes/`，周日统一查；不要用一天证明自己不行。
5. **块之间不跳序**：3.3 清洗的就是 3.2 导出的 CSV，3.4 用同一份数据建库；3.5 可穿插在任意一周。后面的 [阶段 2](./02-math.md) 只补数学直觉，不再重复这里的语法与 pandas。

## 1. 学习目标（能验证）

- 能不看教程，从空文件写出带函数、类、异常处理的 CLI，支持 `add` / `query` / `export` 三个子命令。
- 能不看教程，用 pandas 走完"读入 → 选列筛行 → 缺失值 → groupby → 导出"五步，并说出每步行数变化的原因。
- 能不看教程，在 SQLite 建 3 张表，写出含 `JOIN` 与 `GROUP BY` 的查询，并用 `pandas.read_sql` 读回 DataFrame。
- 能不看教程，用 `git clone/commit/push` 把 `data-tool/` 推到 GitHub，README 里的命令别人能复制运行。
- 能不看教程，举出一个自己遇到的 AI 输出错误，讲清"错在哪、怎么发现、下次怎么验证"，并列出 2 类不该贴给在线工具的数据。
- 能不看教程，解释"缺失值一律填 0 为什么会把结论带偏"，并举一个自己数据里的例子。

## 2. 时间预算

| 块 | 内容 | 周 | 必做/选做 | 产出 |
|---|---|---|---|---|
| 3.1 环境与工具 | uv/venv、Jupyter、Git 三条命令 | 0.5 | 必做 | 能跑通的 `hello.py` + 首次 push |
| 3.2 Python 核心 | 语法、容器、函数、类、异常、文件、argparse | 2 | 必做 | P1-1 成绩管理 CLI |
| 3.3 pandas 五个动作 | 读入、选列筛行、缺失值、groupby、导出 | 1 | 必做 | P1-2 清洗脚本 + 3 条带数字结论 |
| 3.4 SQL 与 SQLite | SQLBolt 18 课、建 3 表、`read_sql` 对照 | 1 | 必做 | 5 条查询与 pandas 结果对照 |
| 3.5 AI 素养阅读 | 幻觉、隐私、能力边界 | 0.5 | 选做 | 3 行反思 + 2 类禁贴数据 |

**合计 5 周（含 1 周缓冲：摊进 3.2 与 3.4 各 2–3 天机动，不额外加周）。精简模式只做"必做"块，4 周（3.1 并入 3.2 前两天，去掉 3.5）。**

## 3. 学习路径

### 3.1 环境与工具（0.5 周，必做）

**目标**：一次装好，后面 5 周不再折腾环境；会 3 条 Git 命令。
**材料**：`uv` 官方安装页（或 `python -m venv`，二选一，不要并存）；Jupyter 官方安装页；GitHub "Hello World" 10 分钟指南。
**练习**：建 `data-tool/` → `uv init` → 装 pandas 与 jupyter → 写 `hello.py` 打印 `pandas.__version__` → `git init`、commit、push 到自己的 GitHub。
**过关标准**：新开终端能 `uv run python hello.py` 打出 pandas 版本号；GitHub 上能看到这次 commit；`notes/env.md` 记下 Python 与 pandas 版本及安装命令。

### 3.2 Python 核心（2 周，必做）

**目标**：能写 100–200 行、拆成 2 个以上文件的脚本；数据用类组织，出错能抛能接。
**材料**：Python 官方教程中文版（主线，读第 3–9 章：流程控制、数据结构、模块、输入输出、错误与异常、类）；Kaggle Learn Python（练习，按 lesson 顺序做前 5 个）；官方教程同时当语法字典。
**练习**：第 1 周每天 10–20 行：列表与字典、切片、函数与默认参数、文件读写、`csv` 模块；第 2 周：类与 `__init__`、自定义异常、`argparse`，把前面代码合成 P1-1 的子命令。每周五把当周代码并进 `data-tool/`，保证还能跑。
**过关标准**：P1-1 的 `add/query/export` 三个子命令都能用；导出走 `csv.writer` 而不是手拼字符串；参数给错时打人话提示而不是 traceback；至少 3 条自动化断言通过（`pytest` 或 `assert` 脚本均可）。

### 3.3 pandas 五个动作（1 周，必做）

**目标**：把"读入、选列筛行、缺失值、groupby、导出"练成肌肉记忆。**本阶段只这五个动作**；`merge` / `pivot` / `pipe` 与广播在阶段 3，别提前展开。
**材料**：pandas 官方 "10 minutes to pandas"（主线，只读 Object creation、Viewing data、Selection、Missing data 四节）；Kaggle Learn Pandas（练习，做前 4 个 lesson）；`read_csv`、`DataFrame.groupby`、`to_csv` 三个 API 页当字典。
**练习**：拿 P1-2 的脏 CSV，五步各写一个函数（`load` / `select` / `clean` / `summarize` / `save`），主脚本按顺序串起来；每步打印一次 `df.shape` 留痕；用 `%timeit` 对比"整列运算"与"逐行 for"各一次，把倍数写进 README。
**过关标准**：`python clean.py data/raw.csv` 一条命令跑完并输出 `report.csv`；同样的输入跑两次结果完全一致；输出 3 条带数字的结论（例：缺考率 7.4%，集中在周三）；能指着代码说出每步行数从 N 到 M 的原因；全程没有 `for` 遍历行。

### 3.4 SQL 与 SQLite（1 周，必做）

**目标**：看懂并写出 `SELECT` / `WHERE` / `JOIN` / `GROUP BY`；能用 pandas 把查询结果读回来对照。
**材料**：SQLBolt（主线，18 课；1–16 课必做，第 16 课就是建表语法，17–18 课改表/删表选做）→ 用它的语法在 SQLite 里建 3 表 → 用 `pandas.read_sql` 读回来对照；SQLite 官方 CLI 文档（查 `.tables` / `.schema` / `.import`）与 `pandas.read_sql` API 页当字典。
**练习**：SQLBolt 每课练习全做；用 `sqlite3` 建 `students` / `courses` / `scores` 三表（含主键与外键），各插 5–10 行；写 5 条查询：单表筛选、`ORDER BY`、两表 `INNER JOIN`、`GROUP BY` + `HAVING`、一条子查询；把结果用 `read_sql` 读进 DataFrame，与 pandas 的 `merge` + `groupby` 结果对照行数与求和值。
**过关标准**：5 条查询的结果与 pandas 对照一致（行数与 `sum` 都对得上）；能解释 `WHERE` 与 `HAVING` 执行位置的区别；能说出 JOIN 后行数为什么变多（一对多）；`.schema` 输出里能看到主键声明。

### 3.5 AI 素养阅读（0.5 周，选做）

**目标**：带着"先验证再采信"的习惯用 AI；知道什么数据不能贴。
**材料**：任选一个 Hugging Face 模型卡（读 Limitations / Bias 段）；OpenAI 或 Anthropic 的使用政策页（数据使用与禁止用途段）；两篇讲幻觉的科普文章即可，不读论文。
**练习**：让 AI 解释一段自己上周写的代码，逐行核对并找出至少 1 处不准确；记录一次亲身遇到的错误输出；列出 3 类不该贴的数据（如身份证号、未公开文档、他人隐私）。
**过关标准**：3 行反思写清"错在哪、怎么发现、下次怎么防"；能说出 2 条隐私红线；对模型卡上的 1 个局限能举出一个对应场景。

## 4. 核心概念速查

| 概念 | 一句话 | 会用在哪 |
|---|---|---|
| 可变与不可变 | list 能原地改，tuple/str 不能；函数传参传的是对象引用 | 排查"改了原变量却没生效" |
| 列表推导 | 一行生成新列表，替代 `append` 循环 | 字段清洗、去空白 |
| 异常处理 | `try` 包住可能失败的 IO，`except` 只接预期的类型 | 读文件、转数字 |
| 自定义异常 | 用类名表达业务错误，比返回 `None` 好排查 | P1-1 的参数校验 |
| 类与 `__init__` | 把数据和方法绑在一起，实例状态在 `self` 上 | P1-1 的 Student/Course |
| 向量化 | 对整列做运算，而不是逐行 for | pandas 的主体写法 |
| 缺失值三态 | 缺失不是 0，也不等于空字符串；先看比例再决定 | 清洗决策 |
| groupby | 按列分组后对每组聚合，结果的索引是分组键 | 报表与 SQL 对照 |
| JOIN | 按 key 横向拼接；一对多会让行数膨胀 | SQL 与阶段 3 的 merge |
| 可复现 | 同输入同输出：固定路径、固定排序、固定随机种子 | 交付与验收 |

## 5. 动手项目

- **P1-1 成绩管理 CLI**：类 + 异常 + 文件读写，`add` / `query` / `export` 三个子命令，导出 CSV。
- **P1-2 脏 CSV 清洗与报表**：五步 pandas 管线，输出 `report.csv` 与 3 条带数字的结论。
- **P1-3 SQLite 三表查询（选做）**：三表 + `JOIN` + `read_sql` 对照，把 3.4 的查询整理成可交付仓库。

项目卡（工时、验收数字、常见坑）见 [projects.md](../projects.md)。

## 6. 检查清单

- [ ] `data-tool/` 已推到 GitHub，README 含 3 条可复制命令，`git log` 至少 5 次提交。
- [ ] P1-1 的 `add/query/export` 都能跑，`export` 出的 CSV 能被 `pd.read_csv` 读入且行数 > 10。
- [ ] P1-2 能从命令行一条命令跑完，输出 3 条带数字的结论，重复运行结果一致。
- [ ] 五步各有一个函数，至少有 3 条断言（例如清洗后行数不大于原始行数）。
- [ ] SQLBolt 完成 1–16 课；SQLite 库有 3 张表，5 条查询与 pandas 对照的行数和求和值一致。
- [ ] 能不看教程手写 `try/except` + 自定义异常，并解释为什么 `except` 里不该只写 `pass`。
- [ ] `notes/` 里有 3 行 AI 反思与 2 类禁贴数据（做过 3.5 才勾）。
- [ ] 能用自己的话在 2 分钟内讲清"为什么数据清洗比模型选择更影响结果"，并举一个缺失值例子。

## 7. 常见误区

- **误区**：先把语法全部学完再碰数据。为什么错：语法只有落在真实数据上才有反馈，纯练习会消耗动力；怎么改：第 1 周就找一份 10 行的 CSV 开写。
- **误区**：用 `for` 循环逐行改 DataFrame。为什么错：慢一到两个数量级，还容易绕过缺失值规则；怎么改：先问"这一列整体怎么算"，用列运算或 `groupby`。
- **误区**：缺失值一律 `fillna(0)`。为什么错：0 会把"没考试"变成"考 0 分"，均值被拉低；怎么改：先看缺失比例与业务含义，再选删除、填中位数或单列标记。
- **误区**：SQL 等以后再说。为什么错：`JOIN` 与 `GROUP BY` 是数据岗的硬门槛，本阶段投入 1 周产出比最高；怎么改：按 3.4 的顺序做完 16 课再走。
- **误区**：把 AI 给的代码直接跑、直接信。为什么错：能跑不等于对，空值与重复常被漏掉；怎么改：用三组输入验证，其中一组含空值和重复行。
- **误区**：同时开三个教程。为什么错：每个都停在第一章，还制造"学过"的错觉；怎么改：一条主线 + 一个练习站，其余进字典区。

## 8. 资源

| 资源 | 类型 | 链接 | 语言 | 费用 | 硬件 | 工作量 | 许可 | 核验 | 用法 |
|---|---|---|---|---|---|---|---|---|---|
| Python 官方教程（中文版） | 文档 | https://docs.python.org/zh-cn/3/tutorial/ | 中文 | 免费 | 无 | 10–12h | PSF 许可 | 2026-12 | 主线，读第 3–9 章，其余当字典 |
| Kaggle Learn Python | 交互课 | https://www.kaggle.com/learn/python | 英文 | 免费（需账号） | 无 | 5–7h | Kaggle 条款 | 2026-12 | 练习，按顺序做前 5 个 lesson |
| pandas "10 minutes to pandas" | 文档 | https://pandas.pydata.org/docs/user_guide/10min.html | 英文 | 免费 | 无 | 2–3h | BSD-3-Clause | 2026-12 | 主线，只读前四节 |
| SQLBolt | 交互课 | https://sqlbolt.com/ | 英文 | 免费（无需登录） | 无 | 6–8h | 未标注 | 2026-12 | SQL 主线，1–16 课必做 |
| 42-AI/bootcamp_python | 题库（不是课程） | https://github.com/42-AI/bootcamp_python | 英文 | 免费 | 无 | 按需 | NOASSERTION | 2026-12 | 2025-02 停更、TeX 源文件，当题做 |
| mayank953/python-ai-crash-course | 题库（不是课程） | https://github.com/mayank953/python-ai-crash-course | 英文 | 免费 | 无 | 按需 | 未标注 | 2026-12 | 38 星小仓库，挑 notebook 练手 |

完整资源卡与核验规则见 [resources.md](../resources.md)。

**本阶段不推荐**：
- Google's Python Class：2011 年前后的静态材料，与"资源要新"的标准冲突，且本轮未确认可用。
- 阿里云《Pandas 入门指南》：文中把 `df.mean()` 说成遇 NaN 返回 NaN，而 pandas 默认 `skipna=True`，照做会形成错误直觉。
- 同时开多门 Python 入门课：本阶段只需要一条主线，第二条只会挤掉动手时间。