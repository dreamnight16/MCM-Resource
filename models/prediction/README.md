# 预测与预报模型

## 总览

预测是数学建模中最常见的需求之一。从赛题趋势看，预测模型正从传统统计方法向深度学习演进，但经典方法（灰色预测、ARIMA）因解释性强、计算快，仍是主力。

## 模型列表

| 模型 | 文档 | 代码 | 适用条件 | 数据需求 |
|------|------|------|---------|---------|
| 灰色预测 | [grey_prediction.md](grey_prediction.md) | `grey_model.py`、`grey_model.m` | 小样本(4-10个)、短期 | 极少 |
| 时间序列分析 | [time_series.md](time_series.md) | `arima.py`、`arima_forecast.m` | 时序数据、中短期 | 中等(30+) |
| 深度学习预测 | 未编写 | `lstm_predictor.py`（需要 TensorFlow） | 长序列、高维数据 | 大量(数千+) |

以下主题只出现在本分类的知识框架里，仓库目前没有对应文档或代码：回归分析、马尔可夫预测、一般神经网络预测、插值与拟合、组合预测。

## 精度评估指标

| 指标 | 公式 | 说明 |
|------|------|------|
| MAE | `mean(abs(y_true - y_pred))` | 平均绝对误差 |
| MAPE | `mean(abs((y_true - y_pred) / y_true)) * 100` | 平均绝对百分比误差 |
| RMSE | `sqrt(mean((y_true - y_pred)^2))` | 均方根误差 |
| R² | `1 - SS_res / SS_tot` | 拟合优度 |
| 后验差比值 C | S2/S1 | 灰色预测专用 |

## 建模步骤

1. **数据审核** — 趋势、季节、噪声、缺失、异常
2. **数据预处理** — 平稳化、差分、归一化
3. **模型选择** — 根据数据量和特性选择
4. **参数估计** — 拟合模型
5. **残差检验** — 白噪声检验、Q检验
6. **预测与区间估计**

## 代码索引

Python 实现在 `algorithms/python/`：
- `grey_model.py` — GM(1,1) 灰色预测
- `arima.py` — ARIMA/SARIMA（statsmodels）
- `lstm_predictor.py` — Keras LSTM 预测（未安装 TensorFlow 时不会运行）

MATLAB 实现在 `algorithms/matlab/`：
- `grey_model.m` — GM(1,1) 灰色预测
- `arima_forecast.m` — ARIMA 预测

## 常见赛题

- 中国人口增长预测（国赛A，2007）
- 太阳影子定位（国赛A，2015）
- 美赛C题 数据洞察类
- 美赛E题 环境趋势预测
