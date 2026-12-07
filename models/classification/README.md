# 分类与判别模型

## 总览

分类模型在国赛B/C题和美赛C题（大数据/数据洞察）中频繁出现。近年来深度学习和集成方法的引入使分类能力大幅提升。

## 模型列表

| 模型 | 文档 | 代码 | 类型 | 特点 |
|------|------|------|------|------|
| 支持向量机(SVM) | 未编写 | `svm_classifier.py`、`svm_classifier.m` | 有监督 | 小样本分类、核技巧；脚本同时含回归接口 |
| 随机森林 | 未编写 | `decision_tree.py` | 有监督 | 可解释性较好、不易过拟合；脚本只实现随机森林 |
| XGBoost/LightGBM | 未编写 | `xgboost_lightgbm.py` | 有监督 | 表格数据常用；需要对应第三方库 |
| 聚类分析 | 未编写 | `clustering.py`、`kmeans.m` | 无监督 | K-means、层次聚类、DBSCAN |
| 贝叶斯方法 | 未编写 | `bayesian_mcmc.py` | 有监督/无监督 | Metropolis-Hastings、贝叶斯更新 |
| NLP基础 | 未编写 | `nlp_basics.py` | — | TF-IDF、LDA、中文分词；Word2Vec 未实现 |

本分类目前没有模型文档，只有可运行代码。Fisher 判别、逻辑回归、Stacking/Blending、朴素贝叶斯分类尚未实现；下面的选择图是通用方法框架，不代表仓库已覆盖其中全部模型。

## 模型选择建议

```
                    有标签？(y已知)
                       │
          ┌────────────┴────────────┐
          ▼ 是                     ▼ 否
    数据量规模？               聚类分析
          │                  K-means/DBSCAN
    ┌─────┴─────┐
    ▼           ▼
  小/中等      大数据
    │           │
  需要可解    追求精度
  释性？       │
  ┌──┴──┐   XGBoost/LightGBM
  ▼     ▼    Stacking
 SVM  决策树
 LR   随机森林
```

## C题数据分析全流程

```
原始数据 → 数据清洗 → 特征工程 → 模型训练 → 评估 → 预测/分类
               │           │           │
               ▼           ▼           ▼
           缺失值处理   TF-IDF      CV调参
           异常值检测   PCA降维      GridSearch
           标准化      特征选择     集成Stacking
```

## 代码索引

Python 实现在 `algorithms/python/`：
- `svm_classifier.py` — SVM 分类与回归
- `decision_tree.py` — 随机森林分类与回归
- `clustering.py` — K-means、肘部法、层次聚类、DBSCAN
- `xgboost_lightgbm.py` — XGBoost/LightGBM 分类与回归
- `nlp_basics.py` — 中文预处理、TF-IDF、LDA
- `bayesian_mcmc.py` — Metropolis-Hastings、贝叶斯更新

MATLAB 实现在 `algorithms/matlab/`：
- `svm_classifier.m` — SVM 分类
- `kmeans.m` — K-means 聚类

## 常见赛题

- DNA序列分类（国赛B，2000）
- 碎纸片的拼接复原（国赛B，2013）
- 美赛C题（大数据/数据洞察，近年每年必出）
