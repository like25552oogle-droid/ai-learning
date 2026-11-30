# 阶段 1：Python 编程基础与数据素养初步（3–5 周）

## 学习目标

- 掌握 Python 基础语法、数据结构、函数、类与异常处理
- **能独立写出数据处理脚本，而不是只做控制台练习**
- **掌握 pandas 的基础操作：读取、筛选、缺失值处理、分组聚合**
- **了解 SQL 的核心概念，能用 SELECT / WHERE / JOIN / GROUP BY 做基础查询**
- 熟悉 Jupyter Notebook / Google Colab 的使用

> **为什么把数据素养放进阶段 1**：AI 任务中大量时间花在“把数据弄对”上。先碰真实数据，能让你在学习语法时始终有“这东西有什么用”的感知，而不是在抽象练习中消耗动力。

---

## 推荐学习顺序

### 第一部分：Python 核心（约 2–3 周）

1. 变量、数据类型、运算符
2. 条件判断（if）与循环（for / while）
3. 列表、元组、字典、集合
4. 函数定义与调用、参数、返回值
5. 文件读写（txt、csv）
6. 面向对象基础（类与对象）
7. 异常处理（try-except）
8. 模块与包的使用

> 每学完一个语法块，立刻用 10–20 行代码处理一小份真实 CSV 数据（哪怕只有 10 行）。**不要先学完所有语法再碰数据**。

### 第二部分：数据素养初步（约 1–2 周，可与第一部分后半段穿插）

9. **pandas 核心**：`DataFrame` 与 `Series`、`read_csv`、`head()`、筛选、`value_counts()`、`groupby`、`fillna` / `dropna`[reference:3]
10. **向量化思维**：理解“用 pandas 操作列”比“写 for 循环逐行处理”快 10–100 倍，先刻意避免 for 循环处理表格[reference:4]
11. **SQL 基础概念**：表、行、列、主键；`SELECT`、`WHERE`、`ORDER BY`、`GROUP BY`、基础 `JOIN`。不需要深入性能优化，目标是“能看懂一条查询在问什么”[reference:5]
12. **数据质量意识**：缺失值、重复值、类型错误、异常值——知道它们为什么会让后续模型出问题

> SQL 基础（SELECT / WHERE / JOIN / GROUP BY）通常 2–4 周可达到“能写基础查询”的水平，但本阶段只要求“概念 + 简单练习”，深度在阶段 3 或后续补强即可[reference:6]。

---

## 推荐资源

### Python 基础

- [ ] **Python 官方教程（中文版）** — 最准确、不过时，适合查语法
- [ ] **Google's Python Class** — 免费、短小，适合快速过一遍基础
- [ ] [mayank953/python-ai-crash-course](https://github.com/mayank953/python-ai-crash-course) — 2026 年更新，包含 notebook、练习和 AI 词汇入门，适合“边学 Python 边建立 AI 语境”[reference:7]
- [ ] [42-AI/bootcamp_python](https://github.com/42-AI/bootcamp_python) — 面向 ML 的 5 天 Python bootcamp，结构紧凑；**注意该仓库更新不频繁，可作为补充而非主线**[reference:8]

### pandas

- [ ] **pandas 官方 “10 minutes to pandas”** — 最短路径跑通核心操作
- [ ] [阿里云 Pandas 入门指南（2026）](https://developer.aliyun.com/article/1709681) — 中文，覆盖 Series / DataFrame、缺失值、分组聚合，示例可直接跑[reference:9]
- [ ] **Kaggle Learn: Pandas** — 交互式、免费，适合在浏览器里边学边练

### SQL

- [ ] **[SQLBolt](https://sqlbolt.com/)** — 无需安装，浏览器交互式学习 SELECT、WHERE、JOIN、GROUP BY，是零基础最经典的起步资源[reference:10]
- [ ] **Mode SQL Tutorial** — 在更真实的数据上练习分析型查询，适合 SQLBolt 之后衔接[reference:11]

> **资源使用原则**：Python 基础选 1 个主线，pandas 选 1 个，SQL 选 1 个。不要同时打开三个教程。

---

## 本阶段检查清单

### Python 核心

- [ ] 能写出带函数、类、异常处理的完整小程序
- [ ] 熟练使用列表和字典，能解释可变与不可变的区别
- [ ] 能读写文本文件和简单 CSV
- [ ] 理解类和对象的基本概念，能写一个简单的类

### 数据素养

- [ ] 能用 pandas 读取 CSV，查看行列数、数据类型、缺失值概况
- [ ] 能用 `groupby` 做一次分组聚合，并用一句话解释结果
- [ ] 能对一份数据做基础清洗（处理缺失值、去重、修正类型）
- [ ] 能写出包含 `SELECT`、`WHERE`、`GROUP BY`、基础 `JOIN` 的查询，并解释每条子句的作用

### 综合

- [ ] 完成至少 1 个带真实数据的小项目，并写一份简短 README
- [ ] 能用自己的话解释：“为什么数据清洗比模型选择更影响结果？”

---

## 建议练习

### 必做

- [ ] **成绩管理程序**：用类管理学生、课程、成绩，支持添加、查询、导出 CSV
- [ ] **CSV 数据分析小项目**：找一份真实 CSV（如公开的销售数据、电影数据），用 pandas 完成“读取 → 清洗 → 分组聚合 → 3 个有洞察的结论”，输出一个 Notebook

### 选做

- [ ] 用 SQLBolt 或 SQLite 对一个简单数据库做查询练习，把结果用 pandas 读出来对照
- [ ] 记录一次“我清洗数据时踩的坑”：某个缺失值或异常值如果不处理，会导致什么错误结论

> 推荐把“CSV 数据分析小项目”作为本阶段的**核心产出**。它同时覆盖 Python、pandas 和“结果解释”，比单纯做计算器更贴近 AI 学习路线的实际需求。

---

## 常见误区

- 先花几周把 Python 语法全部学完，再碰数据——容易失去方向感
- 只做控制台练习题，不读真实 CSV——到了阶段 3 面对真实数据会无从下手
- 把 pandas 当成“另一个 Python 库”来背 API，不理解向量化操作的意义
- 觉得 SQL “以后再学”——实际上基础 SQL 的投入产出比很高，早学早受益
- 收藏多个教程同时看，每个都停在第一章