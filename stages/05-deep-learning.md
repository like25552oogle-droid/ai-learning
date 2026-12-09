# 阶段 5：深度学习（可调试的训练）（8 周）

> **定位**：把"会调库"变成"能写出、能诊断、能交付"的最小深度学习系统。
> **前置**：阶段 2（线代、微积分、概率的直觉）与阶段 4（训练/验证/过拟合纪律）；Python 熟练，能读英文文档。
> **阶段产物**：P5-1 手写 MLP 并用 PyTorch 复现（梯度对得上）；P5-2 CIFAR-10 子集 CNN + Gradio Demo + 推理成本表。

## 0. 怎么用这一阶段

1. **只开一条主线**：`nn-zero-to-hero` 的 micrograd 与 makemore 两段负责"从零"，PyTorch 官方 Learn the Basics 负责"工程"，两者交替推进，不要再开第三门课。
2. **补充只留一个**：`d2l.ai` 当字典（卡住时查对应章节），`fastbook` 前 4 课当"先看到结果"的正反馈，都不从头读到尾。
3. **先跑通再理解**：每块先让脚本跑出数字（loss、准确率、延迟），再回头补公式；没有数字的"学会了"不算。
4. **本阶段不碰 GPT**：`nn-zero-to-hero` 后三集（GPT 从零、tokenizer、GPT-2 复现）**选看，归 6A**，避免与阶段 6 重复。
5. **周节奏**：按 [README](../README.md) 的"每周怎么过"执行；状态只写 `progress.md`，不写进本文件。

## 1. 学习目标（能验证）

- 不看教程，用纯 Python 写出标量自动微分引擎，反向传播结果与 `torch.autograd` 在 1e-6 内一致。
- 能写含设备放置、`model.train()` / `model.eval()` 切换、`torch.no_grad()` 的显式训练/验证循环，并逐行解释作用。
- 能说清 `CrossEntropyLoss` 为什么吃 logits、BatchNorm 的 running statistics 在 eval 下为什么不更新，并各造一个"指标异常"反例。
- 能从 loss / 验证曲线区分过拟合、欠拟合、学习率不当、数据管道错误四类问题，并给出排查顺序。
- 完成一个 CNN 项目：有基线对照，测试准确率、训练时长、单张延迟、模型大小四项数字齐全。
- 用 Gradio 交付本地可交互 Demo，README 写明训练与推理设备、延迟，以及换 CPU 后的预期。

## 2. 时间预算

| 块 | 内容 | 周 | 必做/选做 | 产出 |
|---|---|---|---|---|
| 3.1 | micrograd：标量自动微分 + 梯度验证 | 1.5 | 必做 | 手写 autograd + 对照测试 |
| 3.2 | makemore：bigram → MLP → BatchNorm → 手推反向传播 | 2.5 | 必做 | 5 个递进脚本 + loss 记录 |
| 3.3 | PyTorch 显式训练循环 + CNN | 2.5 | 必做 | P5-1、P5-2 的训练代码 |
| 3.4 | 评估、Gradio Demo 与推理成本 | 1.5 | 必做 | P5-2 的 `app.py` + 成本表 |
| 3.5 | RNN / LSTM 序列建模 | 0.5 | 选做 | 梯度范数曲线 |
| 3.6 | CS231n 选读 | 按需 | 选做 | 诊断清单笔记 |

**合计 8 周（含 1 周缓冲，摊入各块作机动时间）。精简模式只做"必做"块并压到 6 周：micrograd 1 周、makemore 1.5 周、训练循环 + CNN 2 周、评估与部署 1.5 周；选做块不计入合计。**

**算力方案**（先选环境再开练）

| 环境 | 能做什么 | 限制 | 应对 |
|---|---|---|---|
| Colab 免费（T4 16GB） | 3.1–3.4 全部练习 | 会话会断、单次时长有限 | 每个 epoch 存 checkpoint，断线后从 checkpoint 续跑 |
| Kaggle（30 小时/周） | 全部练习，可跑稍大的 CNN | 周配额 30 小时 | 先用小样本调通，再把长训练排进配额 |
| 本地 8GB 显存 | micrograd、makemore、小 CNN（batch ≤ 128） | 显存与散热 | 降 batch 或输入分辨率，混合精度可选 |
| 纯 CPU | micrograd、makemore、MNIST 级 CNN | 慢十倍以上 | 只跑 1–2 epoch 验证管线，正式训练用免费 GPU |

各块"练习"里标了显存下限；低于下限就换环境或降 batch，不要硬跑后得出"跑不动深度学习"的结论。

## 3. 学习路径

### 3.1 micrograd：手写标量自动微分（1.5 周，必做）

**目标**：理解"梯度是沿计算图反向累积的"，并亲手实现一遍。
**材料**：`nn-zero-to-hero` 第 1 集（micrograd，约 2.5 小时）；卡住时看 CS231n 的计算图笔记。
**练习**：实现 `Value` 类（`+`、`*`、`tanh`、`exp`、`relu` 的 `backward`），加拓扑排序与 `loss.backward()`；用 `torch.autograd` 对同一组函数做梯度对照（误差 < 1e-6）；用这个引擎训练一个两层 MLP，在 100 条二维数据上过拟合到 100% 训练准确率。显存下限：无（CPU 即可）。
**过关标准**：能不看笔记重写一遍；能解释为什么必须先做拓扑排序；能说出 `.grad` 为什么要累加而不是覆盖。

### 3.2 makemore：从 bigram 到 MLP 与 BatchNorm（2.5 周，必做）

**目标**：把 3.1 的单个标量扩展到张量级，建立"结构改动 → loss 变化"的因果感。
**材料**：`nn-zero-to-hero` 第 2–5 集（bigram、MLP、activations & gradients、backprop ninja）。
**练习**：顺次写 5 个脚本（bigram 计数、bigram 神经网络、MLP、加 BatchNorm、手推反向传播）；对两层 MLP 手推一次梯度并与 autograd 对照；做一组"有 BN / 无 BN"的对照，记录 loss 曲线与训练稳定性差异。显存下限：1GB（CPU 可跑）。
**过关标准**：能解释 BN 在训练与推理时的两种统计量；能说清学习率过大/过小时的 loss 曲线形状；对照实验的结论能落到具体数字上。

### 3.3 PyTorch 显式训练循环 + CNN（2.5 周，必做）

**目标**：把前两块的手写逻辑搬进 PyTorch，形成可复用的训练模板。
**材料**：PyTorch 官方 Learn the Basics（8–12 小时）；d2l 卷积章节按需查阅。
**练习**：写 `train_one_epoch` / `evaluate` / `save_checkpoint` 三个函数；先在 MNIST 或 FashionMNIST 上跑通；再写 P5-1 的 PyTorch 版并与手写版对 loss；用 CIFAR-10 子集（每类 500 张）搭一个小 CNN，强制显式循环，**`CrossEntropyLoss` 前不加 softmax**；做一次 Dropout 或数据增强的有/无对照。显存下限：4GB（batch 64；8GB 卡可上 batch 128）。
**过关标准**：验证阶段全程 `torch.no_grad()` 且模型处于 `eval()`；训练结束能恢复 `train()`；能解释 `running_mean` 在验证集上为什么不更新。

### 3.4 评估、Gradio 与推理成本（1.5 周，必做）

**目标**：把模型变成别人点得开的 Demo，并给出可比较的成本数字。
**材料**：Gradio 官方 Quickstart（`demo.launch()` 即可本地跑通）；P5-2 的项目卡。
**练习**：上传图片 → 返回 top-3 类别与概率；准备 10 张错误案例并写出原因；测 CPU 与 GPU 下单张延迟（100 次取中位数）、模型文件大小、训练总时长；把三项数字写进 README 的"成本"一节。显存下限：推理 2GB。
**过关标准**：换一台没有 GPU 的机器也能按 README 跑起来；能说出延迟主要花在预处理、前向还是排队上；成本表能支撑"这个模型该不该上线"的判断。

### 3.5 RNN / LSTM 序列建模（0.5 周，选做）

**目标**：知道序列模型适合什么、在哪里失效，能解释梯度消失与爆炸。
**材料**：d2l 序列模型章节；CS231n 的 RNN 笔记。
**练习**：用 LSTM 做 IMDB 子集（2000 条）情感分类，记录每个 epoch 的梯度范数；加梯度裁剪后再跑一次，对比曲线。显存下限：2GB。
**过关标准**：能说清为什么本阶段主线用 CNN 而不是 RNN，以及什么任务上 RNN 仍然合理。

### 3.6 CS231n 选读：诊断与调参（按需，选做）

**目标**：补齐初始化、正则化、学习率调度与评估诊断的清单。
**材料**：CS231n 课程笔记的计算图、初始化、正则化、训练诊断四节（6–10 小时选读）。
**练习**：把"训练/评估诊断"整理成自己的 README 模板，用它定位一次真实问题。
**过关标准**：清单里的每一项都能对应到一个跑过的实验或一条见过的曲线。

## 4. 核心概念速查

| 概念 | 一句话 | 会用在哪 |
|---|---|---|
| 计算图 | 把前向运算记成有向图，反向按链式法则累积梯度 | 3.1 手写 autograd |
| 形状与广播 | 张量对不上时先打印 `shape`，不要猜 | 3.2–3.3 的报错排查 |
| logits / softmax | `CrossEntropyLoss` 内部已含 log-softmax，输入必须是 logits | 3.3 分类头 |
| BatchNorm | 训练用 batch 统计量，推理用 running 统计量 | 3.2 对照、3.3 评估 |
| train / eval | Dropout 与 BN 在两种模式下行为不同 | 3.3 训练循环 |
| `no_grad` | 验证与推理不建图，省显存也防误更新 | 3.3、3.4 |
| 感受野 | 一层卷积能"看到"的输入范围，决定堆几层 | 3.3 CNN 结构 |
| 过拟合信号 | 训练 loss 降、验证 loss 升，差距持续扩大 | 3.3 诊断 |
| checkpoint | 权重 + 优化器状态 + epoch，断线续跑的必需品 | 3.3、Colab 断线 |
| 推理延迟 | 单样本端到端耗时，与 batch、设备、预处理都有关 | 3.4 成本表 |

## 5. 动手项目

- **P5-1（必做，配合 3.1–3.3）**：micrograd 风格的标量 autograd + 两层 MLP，再用 PyTorch 复现同一网络，两边梯度与 loss 曲线对得上。
- **P5-2（必做，配合 3.3–3.4）**：CIFAR-10 子集 CNN，显式训练循环，附 Gradio Demo 与推理成本表。
- **P5-3（选做，归 6A）**：GPT 复现不在本阶段做，见 [06-llm-genai.md](./06-llm-genai.md) 的 6A 部分。

项目卡（工时、验收数字、常见坑）见 [projects.md](../projects.md)。

## 6. 检查清单

- [ ] 能手写标量 autograd，并通过与 `torch.autograd` 的梯度对照测试
- [ ] 训练循环含设备放置、`train()` / `eval()` 切换、`no_grad()`，且能逐行解释
- [ ] 能解释 `CrossEntropyLoss` 为何吃 logits，并复现"多加一次 softmax"导致的梯度异常
- [ ] 能解释 BatchNorm 的 running statistics 为何在 eval 下不更新，做过一次 BN 或 Dropout 对照
- [ ] 能从一条 loss 曲线列出 3 个可能原因并按顺序排查，记录排查结果
- [ ] P5-2 有基线对照、测试准确率、训练时长、单张延迟、模型大小五项数字
- [ ] Gradio Demo 能在本地 `demo.launch()` 跑通，换一台无 GPU 机器也能按 README 复现
- [ ] 做过一次断点续跑：从 checkpoint 恢复后 loss 连续，而不是从头开始

## 7. 常见误区

- **只看视频不写代码**：`nn-zero-to-hero` 的价值在"从零构建"的过程，跳过手写等于看了一场高质量科普。
- **依赖高层 API 跳过显式循环**：loss 不降、指标异常、显存爆炸时，没有显式循环就没有可观测的中间状态。
- **验证时忘记 `model.eval()` 或 `torch.no_grad()`**：BN 与 Dropout 行为不同，忘记切换会得到系统性偏置的评估。
- **在 `CrossEntropyLoss` 前加 softmax**：内部已含 log-softmax，重复加会把梯度压扁，表现为"训练很慢但看不出错"。
- **把 Gradio 与成本估算留到阶段 7**：本阶段做一次，后续选模型才会天然带着"能不能部署"的视角。
- **一上来就追大模型与大 batch**：8GB 显存跑不动通常是 batch、输入分辨率或混合精度没调，不是"深度学习太难"。

## 8. 资源

| 资源 | 类型 | 链接 | 语言 | 费用 | 硬件 | 工作量 | 许可 | 核验 | 用法 |
|---|---|---|---|---|---|---|---|---|---|
| karpathy/nn-zero-to-hero | 视频+代码 | [链接](https://github.com/karpathy/nn-zero-to-hero) | 英 | 免费 | CPU 可跑，后段 GPU 更快 | 9 个视频，约 20–25h | MIT | 2026-12 | 主线 3.1–3.2（2024-08 后停更，内容常青） |
| PyTorch Learn the Basics | 官方教程 | [链接](https://pytorch.org/tutorials/beginner/basics/intro.html) | 英 | 免费 | CPU | 8–12h | BSD-3-Clause | 2026-12 | 主线 3.3 的训练循环模板 |
| d2l.ai | 在线教材 | [链接](https://d2l.ai/) | 中/英 | 免费 | GPU 可选 | 按需查阅，Basics 1–8 约 20h | CC BY-SA 4.0 | 2026-12 | 字典：卷积、序列、优化器（en 2024-08 / zh 2024-07 后未更新） |
| fastai/fastbook | 教材+notebook | [链接](https://github.com/fastai/fastbook) | 英 | 免费 | 单卡 GPU 更好 | 前 4 课约 10h | GPL-3.0（代码） | 2026-12 | 补充：自顶向下找感觉（2026-10 仍更新） |
| microsoft/AI-For-Beginners | 课程 | [链接](https://github.com/microsoft/AI-For-Beginners) | 多语 | 免费 | CPU | 24 课 / 12 周，选读约 8h | MIT | 2026-12 | 广度查漏，不替代主线 |
| Stanford CS231n 笔记 | 课程笔记 | [链接](https://cs231n.github.io/) | 英 | 免费 | 无 | 6–10h 选读 | 见站点 | 2026-12 | 选做 3.6 的诊断清单 |

**本阶段不推荐**：
- 只教 `model.fit()` 或一键封装的"几小时入门"教程：出问题时没有可观测状态，与 3.3 的目标相反。
- 把 `nn-zero-to-hero` 当"刷完视频"任务：20–25 小时看完不难，难的是每集都自己重写一遍。
- 在本阶段啃 GPT 三集：与阶段 6A 重复，还会挤掉训练纪律的练习时间，选看即可。