# 优化与控制模型

## 总览

优化问题在数学建模竞赛中**每届必出**，是最高频的模型类别。核心思想：在约束条件下寻找使目标函数最优的决策方案。

## 模型列表

| 模型 | 文档 | 代码 | 关键词 |
|------|------|------|--------|
| 线性规划 | [linear_programming.md](linear_programming.md) | `lp_solver.py` | 单纯形法、对偶理论、灵敏度分析 |
| 整数规划 | 未编写 | `integer_programming.py` | 分支定界、0-1 规划、指派问题 |
| 图论优化 | 未编写 | `dijkstra.py`、`floyd.py`、`kruskal.py`、`prim.py` | 最短路径、最小生成树 |
| 博弈论 | 未编写 | `game_theory.py` | 纯策略纳什均衡、混合策略、拍卖 |
| 智能优化 | 未编写 | `genetic_algorithm.py`、`particle_swarm.py`、`simulated_annealing.py` | GA、PSO、SA |

以下主题只出现在本分类的知识框架里，仓库目前没有对应文档或代码：非线性规划、动态规划、多目标优化、排队论、投资组合优化、调度优化。最大流和 TSP 也没有单独实现。

## 模型选择决策树

```
                    问题类型
                       │
          ┌────────────┼────────────┐
          ▼            ▼            ▼
      连续变量      离散变量      网络结构
          │            │            │
    ┌─────┴──┐    ┌───┴───┐    ┌──┴──┐
    │线性目标│    │小规模 │    │图论 │
    └────┬───┘    └───┬───┘    └──┬──┘
         │            │           │
    线性规划      分支定界     dijkstra / floyd
    ┌────┴───┐      ┌─┴──┐     kruskal / prim
    │非线性  │      │大规模│   最小生成树
    │目标    │      └─┬──┘
    └──┬───┘         │
    非线性规划      智能算法
    （未实现）       GA/PSO/SA
```

## 代码索引

Python 实现在 `algorithms/python/`：
- `lp_solver.py` — 线性规划与 0-1 整数规划（SciPy linprog + PuLP）
- `integer_programming.py` — 整数规划示例（PuLP）
- `genetic_algorithm.py` — 遗传算法
- `particle_swarm.py` — 粒子群算法
- `simulated_annealing.py` — 模拟退火
- `game_theory.py` — 纳什均衡与拍卖
- `dijkstra.py` / `floyd.py` — 最短路径
- `kruskal.py` / `prim.py` — 最小生成树

MATLAB 目录目前没有优化类脚本。

## 相关赛事指南

- [美赛 B 题（离散/优化）](../../competitions/mcm-icm.md)
- [国赛 B 题（优化决策）](../../competitions/cumcm.md)
- [MathorCup（企业优化题）](../../competitions/mathorcup.md)
