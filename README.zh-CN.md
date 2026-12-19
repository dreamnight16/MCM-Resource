**Language:** [English](README.md) | [简体中文](README.zh-CN.md) | [繁體中文](README.zh-Hant.md) | [日本語](README.ja.md)

# 数学建模竞赛知识库

数学建模竞赛知识库。以数学模型和可运行代码为主，论文写作为辅，覆盖 Python 和 MATLAB。

<p align="center">
  <img src="docs/structure.svg" alt="结构：五份完整模型文档、五个仅有索引的类别、37 个可运行脚本、74 个测试、竞赛指南、模板、可选 AI 工具与 CI 检查" width="100%">
</p>
<p align="center"><sub>五份完整模型文档、五个仅有索引的类别、37 个独立脚本与 74 个测试。</sub></p>

## 目录结构

```
MCM-Resource/
├── README.md                    ← 你在这里
├── requirements.txt             # Python 依赖（核心 + 可选依赖）
├── pyproject.toml               # pytest + ruff + coverage 配置
├── pyrightconfig.json           # 类型检查配置
├── models/                      # 模型索引与实际存在的模型文档
│   ├── evaluation/              # ahp.md、topsis.md
│   ├── optimization/            # linear_programming.md
│   ├── prediction/              # grey_prediction.md、time_series.md
│   ├── classification/          # 仅分类索引
│   ├── differential/            # 仅分类索引
│   ├── statistics/              # 仅分类索引
│   ├── simulation/              # 仅分类索引
│   └── auxiliary/               # 仅分类索引
├── algorithms/                  # 可运行代码
│   ├── python/                  # 29 个可独立运行的脚本
│   │   └── tests/               # pytest 测试（74 个）
│   └── matlab/                  # 8 个可独立运行的脚本
├── competitions/                # 4 份赛事专项指南
├── templates/
│   ├── latex/mcm_template.tex
│   └── python/                  # 数据处理与可视化模板
├── ai-tools/                    # 可选的 AI 提示词、Skill 说明与流程
│   ├── prompts/
│   ├── skills/
│   └── workflow/
├── data/                        # 3 个示例 CSV + 说明
├── .github/                     # CI + Issue/PR 模板
├── papers/                      # 论文分析模板（占位）
├── notes/                       # 学习笔记模板（占位）
└── tools/                       # 计划中的辅助工具（仅 README）
```

## 赛事-方法速查矩阵

| 赛题特征 | 入口 | 现有内容 |
|---------|------|---------|
| 需要找最优方案 | `models/optimization/` | [linear_programming.md](models/optimization/linear_programming.md)；`lp_solver.py`、`integer_programming.py`、`genetic_algorithm.py` |
| 需要排名/打分 | `models/evaluation/` | [ahp.md](models/evaluation/ahp.md)、[topsis.md](models/evaluation/topsis.md)；`entropy_weight.py`、`fuzzy_comprehensive.py` |
| 预测未来趋势 | `models/prediction/` | [grey_prediction.md](models/prediction/grey_prediction.md)、[time_series.md](models/prediction/time_series.md)；`arima.py`、`lstm_predictor.py` |
| 分类/聚类 | `models/classification/` | 仅有分类索引；`svm_classifier.py`、`decision_tree.py`、`clustering.py`、`xgboost_lightgbm.py` |
| 物理/工程建模 | `models/differential/` | 仅有分类索引；`ode_solver.py`（尚无专项文档） |
| 政策评估/因果推断 | `models/statistics/` | 仅有分类索引；`did.py`（尚无专项文档） |
| 不确定性/随机问题 | `models/simulation/` | 仅有分类索引；`monte_carlo.py`、`system_dynamics.py` |
| 文本数据处理 | `models/classification/` | 仅有分类索引；`nlp_basics.py`、`clustering.py` |
| 金融数据 | `models/optimization/` + `models/statistics/` | `lp_solver.py`；[time_series.md](models/prediction/time_series.md)；`arima.py` |
| 需要 AI 辅助 | `ai-tools/` | [stage-prompts.md](ai-tools/prompts/stage-prompts.md)、[claude-skill.md](ai-tools/skills/claude-skill.md)、[ai-workflow.md](ai-tools/workflow/ai-workflow.md) |

## AI 辅助工具

各赛事对 AI 工具的规定按年份和赛事不同，使用前请查阅当届官方规则。`ai-tools/` 目录提供可选参考：
- **[分阶段提示词模板](ai-tools/prompts/stage-prompts.md)** — 选题、建模、代码与写作阶段的提示词
- **[改写 AI 生成文本](ai-tools/prompts/anti-ai-writing.md)** — 风格提示词与 20 条检查清单
- **[Claude Code Skill](ai-tools/skills/claude-skill.md)** — 数学建模工作的 Claude Code 技能配置
- **[AI 辅助全流程](ai-tools/workflow/ai-workflow.md)** — 96 小时时间线 + AI 检查清单

`ai-tools/` 目录是可选的。模型文档、可运行算法、赛事指南、模板、示例
数据和测试均不调用 AI 服务，也不需要账号或凭据。

## 赛事参考

| 梯队 | 赛事 | 时间 | 核心题型 |
|------|------|------|---------|
| 1 | **MCM/ICM 美赛** | 1月底 | A连续 B离散 C大数据 D运筹 E环境 F政策 |
| 1 | **CUMCM 国赛** | 9月中 | A工程机理 B优化决策 C数据分析 |
| 1 | **华为杯 研赛** | 9月底 | 研究生级别，六大方向 |
| 2 | **MathorCup 妈妈杯** | 4月中 | 企业实际问题（阿里、滴滴等出题） |
| 2 | **统计建模大赛** | 5月 | 主题制，偏计量 DID/RDD/面板数据 |
| 2 | **电工杯** | 5月底 | 电力/能源方向，免费 |
| 2 | **深圳杯** | 7-8月 | 开放题，高难度 |
| 2 | **APMCM 亚太赛** | 11月 | 全英文，美赛模拟 |
| 专 | **泰迪杯** | 4月 | 大数据/数据挖掘 |
| 专 | **大湾区杯** | 11月 | 金融数学建模 |

已有专项指南的赛事：MCM/ICM 美赛、CUMCM 国赛、MathorCup 妈妈杯、统计建模大赛；其余赛事仅作参考。

## 使用指引

### 快速开始

1. **安装依赖** → 只装核心栈：`pip install numpy scipy pandas scikit-learn matplotlib`；`pip install -r requirements.txt` 会安装全部可选依赖（含 TensorFlow、XGBoost）
2. **确定赛题类型** → 查阅上方速查矩阵定位模型目录
3. **阅读模型文档** → 现有文档覆盖 AHP、TOPSIS、线性规划、灰色预测和时间序列；各分类 README 标明哪些已写文档、哪些尚无文档
4. **运行代码示例** → `algorithms/{python,matlab}/` 下有独立可运行的实现
5. **套用论文模板** → `templates/latex/` 提供美赛/国赛论文模板

### 模型文档结构

每篇模型文档包含：
1. 模型原理（数学公式 + 直观解释）
2. 适用场景（赛事题型 + 典型赛题举例）
3. 建模步骤（分步说明）
4. 代码位置与实现说明（Python + MATLAB）
5. 注意事项（优缺点、常见坑、调参建议）
6. 论文呈现建议（公式编号、图表类型、结论写法）
7. 参考资料

### 代码使用

```bash
# 安装依赖
pip install -r requirements.txt

# 运行单个算法示例
python algorithms/python/grey_model.py

# MATLAB 示例（在 MATLAB 中运行）
run('algorithms/matlab/grey_model.m')
```

每个文件包含 `if __name__ == '__main__':`（Python）或内置示例数据（MATLAB），可直接运行验证。

### 开发指南

```bash
# 运行全部测试（74 个；未安装 PuLP 时跳过可选的整数规划测试）
pytest algorithms/python/tests/ -v

# 运行测试并生成覆盖率报告
pip install pytest-cov
pytest algorithms/python/tests/ --cov=algorithms/python --cov-report=term-missing

# 代码风格检查（仅提示；现有代码存在已知问题）
pip install ruff
ruff check algorithms/python/ --ignore E501,N802,N803
```

CI（GitHub Actions）在推送到 `master` 或 `main`、以及针对这两个分支的 PR 时运行 `pytest` 和 Markdown 链接检查。Ruff 命令带 `|| true`，只提示、不阻断构建。

## 模型分类总览

### 优化与控制 — `models/optimization/`
**已写文档：** 线性规划。**已实现：** LP/ILP（`lp_solver.py`、`integer_programming.py`）、遗传算法、粒子群、模拟退火、Dijkstra/Floyd/Kruskal/Prim、博弈论。非线性规划、动态规划、多目标优化、排队论、投资组合和调度优化目前只有索引，没有专项文档或实现。

### 评价与决策 — `models/evaluation/`
**已写文档：** AHP 和 TOPSIS。**已实现：** 除 AHP、TOPSIS 外，还有熵权法（`entropy_weight.py`）和模糊综合评价（`fuzzy_comprehensive.py`）。灰色关联、PCA、DEA、秩和比、因子分析和组合评价只出现在分类索引里，没有文档或代码。

### 预测与预报 — `models/prediction/`
**已写文档：** 灰色预测和时间序列。**已实现：** 灰色模型（`grey_model.py`）、ARIMA（`arima.py`），以及需要 TensorFlow 的可选 LSTM 预测。回归、马尔可夫预测、插值拟合、组合预测和其他神经网络变体只在索引中列出，没有实现。

### 分类与判别 — `models/classification/`
尚无专项模型文档，分类 README 目前只作索引。**已实现：** SVM、随机森林（`decision_tree.py`）、K-means/层次聚类/DBSCAN、XGBoost/LightGBM、TF-IDF 与 LDA 文本工具、贝叶斯 MCMC。普通决策树、Fisher 判别、逻辑回归和 Stacking/Blending 集成只有索引，没有对应文件。

### 机理分析 — `models/differential/`
尚无专项模型文档，分类 README 目前只作索引。**已实现：** 一个 ODE 求解文件（`ode_solver.py`），含 `solve_ivp` 封装、手写 RK4、相图，以及 logistic 增长、Lotka-Volterra、SIR、SEIR 示例方程。PDE 数值解、专门的稳定性分析、扩散、量纲分析和运动学未实现。

### 统计与计量 — `models/statistics/`
尚无专项模型文档，分类 README 目前只作索引。**已实现：** 双重差分（`did.py`）。面板数据、RDD、工具变量、中介/调节效应、SEM、空间计量、生存分析和合成控制只有索引，没有代码。

### 仿真与模拟 — `models/simulation/`
尚无专项模型文档，分类 README 目前只作索引。**已实现：** 蒙特卡洛模拟和系统动力学。元胞自动机、Agent-Based 建模和 Bootstrap 只有索引，没有代码。

### 通用辅助 — `models/auxiliary/`
尚无专项模型文档，分类 README 目前只作索引。**已实现：** 灵敏性分析（`sensitivity_analysis.py`）和基础预处理（`normalize.py`：五种缩放、缺失值填充、IQR 异常值检测）。特征工程、相关性分析、稳健性/不确定性分析、PCA 和多重插补只有索引，没有代码。

---

<div align="center">
  <a href="README.md">English</a> |
  <a href="README.zh-CN.md">简体中文</a> |
  <a href="README.zh-Hant.md">繁體中文</a> |
  <a href="README.ja.md">日本語</a>
</div>
