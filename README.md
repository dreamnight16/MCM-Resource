**Language:** [English](README.md) | [简体中文](README.zh-CN.md) | [繁體中文](README.zh-Hant.md) | [日本語](README.ja.md)

# Mathematical Modeling Contest Knowledge Base

A knowledge base for mathematical modeling competitions. It focuses on mathematical models with runnable code, with thesis writing as a supplement, and covers Python and MATLAB.

<p align="center">
  <img src="docs/structure.svg" alt="Structure: five documented models, five index-only categories, 37 runnable scripts, 74 tests, competition guides, templates, optional AI tools, and CI checks" width="100%">
</p>
<p align="center"><sub>Five complete model documents, five index-only categories, 37 standalone scripts, and 74 tests.</sub></p>

## Directory Structure

```
MCM-Resource/
├── README.md                    ← You are here
├── requirements.txt             # Python dependencies (core + optional extras)
├── pyproject.toml               # pytest + ruff + coverage configuration
├── pyrightconfig.json           # Type checking configuration
├── models/                      # Model indexes and the model docs that exist
│   ├── evaluation/              # ahp.md, topsis.md
│   ├── optimization/            # linear_programming.md
│   ├── prediction/              # grey_prediction.md, time_series.md
│   ├── classification/          # category index only
│   ├── differential/            # category index only
│   ├── statistics/              # category index only
│   ├── simulation/              # category index only
│   └── auxiliary/               # category index only
├── algorithms/                  # Runnable code
│   ├── python/                  # 29 standalone scripts
│   │   └── tests/               # pytest suite (74 tests)
│   └── matlab/                  # 8 standalone scripts
├── competitions/                # 4 competition-specific guides
├── templates/
│   ├── latex/mcm_template.tex
│   └── python/                  # data processing + visualization templates
├── ai-tools/                    # Optional AI prompts, skill guide, workflow
│   ├── prompts/
│   ├── skills/
│   └── workflow/
├── data/                        # 3 sample CSV files + README
├── .github/                     # CI + issue/PR templates
├── papers/                      # Paper-analysis template (placeholder)
├── notes/                       # Study-note template (placeholder)
└── tools/                       # Planned helper tools (README only)
```

## Competition-Method Quick Reference Matrix

| Problem Feature | Start Here | Available Material |
|---------------|------------|--------------------|
| Need optimal solution | `models/optimization/` | [linear_programming.md](models/optimization/linear_programming.md); `lp_solver.py`, `integer_programming.py`, `genetic_algorithm.py` |
| Need ranking/scoring | `models/evaluation/` | [ahp.md](models/evaluation/ahp.md), [topsis.md](models/evaluation/topsis.md); `entropy_weight.py`, `fuzzy_comprehensive.py` |
| Predict future trends | `models/prediction/` | [grey_prediction.md](models/prediction/grey_prediction.md), [time_series.md](models/prediction/time_series.md); `arima.py`, `lstm_predictor.py` |
| Classification/Clustering | `models/classification/` | Category index only; `svm_classifier.py`, `decision_tree.py`, `clustering.py`, `xgboost_lightgbm.py` |
| Physics/Engineering modeling | `models/differential/` | Category index only; `ode_solver.py` (no dedicated model docs yet) |
| Policy evaluation/Causal inference | `models/statistics/` | Category index only; `did.py` (no dedicated model docs yet) |
| Uncertainty/Stochastic problems | `models/simulation/` | Category index only; `monte_carlo.py`, `system_dynamics.py` |
| Text data processing | `models/classification/` | Category index only; `nlp_basics.py`, `clustering.py` |
| Financial data | `models/optimization/` + `models/statistics/` | `lp_solver.py`; [time_series.md](models/prediction/time_series.md); `arima.py` |
| Need AI assistance | `ai-tools/` | [stage-prompts.md](ai-tools/prompts/stage-prompts.md), [claude-skill.md](ai-tools/skills/claude-skill.md), [ai-workflow.md](ai-tools/workflow/ai-workflow.md) |

## AI-Assisted Tools

Contest rules on AI tools vary by year and competition; check the current official rules before using any AI service. The `ai-tools/` directory contains optional reference material:
- **[Stage-Specific Prompt Templates](ai-tools/prompts/stage-prompts.md)** — Prompts for topic selection, modeling, coding, and writing
- **[Editing AI-Generated Text](ai-tools/prompts/anti-ai-writing.md)** — Style prompts and a 20-item checklist for revising drafts
- **[Claude Code Skill](ai-tools/skills/claude-skill.md)** — Math modeling skill configuration for Claude Code
- **[AI-Assisted Full Workflow](ai-tools/workflow/ai-workflow.md)** — 96-hour timeline and AI usage checklist

The `ai-tools/` directory is optional. The model documentation, runnable
algorithms, competition guides, templates, sample data, and tests work without
an AI service, account, or credential.

## Competition Reference

| Tier | Competition | Time | Core Problem Types |
|------|------------|------|-------------------|
| 1 | **MCM/ICM** | Late January | A Continuous B Discrete C Data Insights D Operations Research E Environmental F Policy |
| 1 | **CUMCM (China National)** | Mid-September | A Engineering Mechanism B Optimization Decision C Data Analysis |
| 1 | **Huawei Cup (Graduate)** | Late September | Graduate level, six major directions |
| 2 | **MathorCup** | Mid-April | Real-world corporate problems (set by Alibaba, Didi, etc.) |
| 2 | **Statistics Modeling Contest** | May | Thematic, focuses on econometrics DID/RDD/Panel Data |
| 2 | **Electrical Engineering Cup** | Late May | Power/Energy direction, free |
| 2 | **Shenzhen Cup** | July-August | Open-ended problems, high difficulty |
| 2 | **APMCM (Asia-Pacific)** | November | Full English, MCM simulation |
| S | **Teddy Cup** | April | Big Data/Data Mining |
| S | **Greater Bay Area Cup** | November | Financial Mathematical Modeling |

Detailed guides exist for MCM/ICM, CUMCM, MathorCup, and the Statistics Modeling Contest; other entries are listed for reference.

## Usage Guide

### Quick Start

1. **Install dependencies** → install the core stack with `pip install numpy scipy pandas scikit-learn matplotlib`; `pip install -r requirements.txt` pulls every optional dependency, including TensorFlow and XGBoost
2. **Determine the problem type** → Refer to the quick reference matrix above to locate the model directory
3. **Read the model documentation** → model docs exist for AHP, TOPSIS, linear programming, grey prediction, and time series; each category README lists what is documented and what is not
4. **Run code examples** → `algorithms/{python,matlab}/` contains independently runnable implementations
5. **Apply thesis templates** → `templates/latex/` contains an MCM/CUMCM thesis template

### Model Document Structure

Each model document contains:
1. Model principles (mathematical formulas + intuitive explanations)
2. Applicable scenarios (competition problem types + typical problem examples)
3. Modeling steps (step-by-step instructions)
4. Code locations and implementation notes (Python + MATLAB)
5. Important notes (pros and cons, common pitfalls, parameter tuning suggestions)
6. Thesis presentation suggestions (equation numbering, chart types, conclusion writing)
7. References

### Code Usage

```bash
# Install dependencies
pip install -r requirements.txt

# Run a single algorithm example
python algorithms/python/grey_model.py

# MATLAB example (run in MATLAB)
run('algorithms/matlab/grey_model.m')
```

Each file includes `if __name__ == '__main__':` (Python) or built-in example data (MATLAB), and can be run directly for verification.

### Development

```bash
# Run all tests (74 tests; the optional PuLP test is skipped if PuLP is absent)
pytest algorithms/python/tests/ -v

# Run tests with coverage report
pip install pytest-cov
pytest algorithms/python/tests/ --cov=algorithms/python --cov-report=term-missing

# Lint check (advisory; existing code has known violations)
pip install ruff
ruff check algorithms/python/ --ignore E501,N802,N803
```

CI (GitHub Actions) runs `pytest` and a markdown link check on pushes and pull requests to `master` or `main`. Ruff runs with `|| true`, so its findings are advisory and do not fail the build.

## Model Classification Overview

### Optimization and Control — `models/optimization/`
**Documented:** linear programming. **Implemented:** LP/ILP (`lp_solver.py`, `integer_programming.py`), genetic algorithm, particle swarm, simulated annealing, Dijkstra/Floyd/Kruskal/Prim, game theory. Nonlinear programming, dynamic programming, multi-objective optimization, queuing theory, portfolio optimization, and scheduling have no dedicated doc or implementation in this repository yet.

### Evaluation and Decision Making — `models/evaluation/`
**Documented:** AHP and TOPSIS. **Implemented:** entropy weights (`entropy_weight.py`) and fuzzy comprehensive evaluation (`fuzzy_comprehensive.py`), in addition to AHP and TOPSIS. Grey relational analysis, PCA, DEA, rank-sum ratio, factor analysis, and combined evaluation are only listed in the category index, without docs or code.

### Prediction and Forecasting — `models/prediction/`
**Documented:** grey prediction and time series. **Implemented:** grey model (`grey_model.py`), ARIMA (`arima.py`), and an optional LSTM predictor that needs TensorFlow. Regression, Markov prediction, interpolation/fitting, combined forecasting, and other neural-network variants are listed in the category index but not implemented here.

### Classification and Discrimination — `models/classification/`
No dedicated model docs are written yet; the category README is the index. **Implemented:** SVM, random forest (`decision_tree.py`), K-means/hierarchical clustering/DBSCAN, XGBoost/LightGBM, TF-IDF and LDA text utilities, and Bayesian MCMC. A plain decision tree, Fisher discriminant, logistic regression, and stacking/blending ensembles are listed in the index but have no matching file.

### Mechanistic Analysis — `models/differential/`
No dedicated model docs are written yet; the category README is the index. **Implemented:** an ODE solver file (`ode_solver.py`) with a `solve_ivp` wrapper, manual RK4, phase portraits, and logistic growth, Lotka-Volterra, SIR, and SEIR example equations. PDE numerics, dedicated stability analysis, diffusion, dimensional analysis, and kinematics are not implemented.

### Statistics and Econometrics — `models/statistics/`
No dedicated model docs are written yet; the category README is the index. **Implemented:** difference-in-differences (`did.py`). Panel data, RDD, instrumental variables, mediation/moderation, SEM, spatial econometrics, survival analysis, and synthetic control are listed in the index but have no code.

### Simulation and Modeling — `models/simulation/`
No dedicated model docs are written yet; the category README is the index. **Implemented:** Monte Carlo simulation and system dynamics. Cellular automata, agent-based modeling, and bootstrap are listed in the index but have no code.

### General Auxiliary — `models/auxiliary/`
No dedicated model docs are written yet; the category README is the index. **Implemented:** sensitivity analysis (`sensitivity_analysis.py`) and basic preprocessing (`normalize.py`: five scaling methods, missing-value filling, IQR outlier detection). Feature engineering, correlation analysis, robust/uncertainty analysis, PCA, and multiple imputation are listed in the index but have no code.

---

<div align="center">
  <a href="README.md">English</a> |
  <a href="README.zh-CN.md">简体中文</a> |
  <a href="README.zh-Hant.md">繁體中文</a> |
  <a href="README.ja.md">日本語</a>
</div>
