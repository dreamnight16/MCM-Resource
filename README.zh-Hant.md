**Language:** [English](README.md) | [简体中文](README.zh-CN.md) | [繁體中文](README.zh-Hant.md) | [日本語](README.ja.md)

# 數學建模競賽知識庫

數學建模競賽知識庫。以數學模型和可執行程式碼為主，論文寫作為輔，涵蓋 Python 和 MATLAB。

<p align="center">
  <img src="docs/structure.svg" alt="結構：五份完整模型文件、五個僅有索引的類別、37 個可執行腳本、74 個測試、競賽指南、範本、選用 AI 工具與 CI 檢查" width="100%">
</p>
<p align="center"><sub>五份完整模型文件、五個僅有索引的類別、37 個獨立腳本與 74 個測試。</sub></p>

## 目錄結構

```
MCM-Resource/
├── README.md                    ← 你在這裡
├── requirements.txt             # Python 依賴（核心 + 選用）
├── pyproject.toml               # pytest + ruff + coverage 設定
├── pyrightconfig.json           # 型別檢查設定
├── models/                      # 模型索引與實際存在的模型文件
│   ├── evaluation/              # ahp.md、topsis.md
│   ├── optimization/            # linear_programming.md
│   ├── prediction/              # grey_prediction.md、time_series.md
│   ├── classification/          # 僅分類索引
│   ├── differential/            # 僅分類索引
│   ├── statistics/              # 僅分類索引
│   ├── simulation/              # 僅分類索引
│   └── auxiliary/               # 僅分類索引
├── algorithms/                  # 可執行程式碼
│   ├── python/                  # 29 個可獨立執行的腳本
│   │   └── tests/               # pytest 測試（74 個）
│   └── matlab/                  # 8 個可獨立執行的腳本
├── competitions/                # 4 份賽事專項指南
├── templates/
│   ├── latex/mcm_template.tex
│   └── python/                  # 資料處理與視覺化模板
├── ai-tools/                    # 選用的 AI 提示詞、Skill 說明與流程
│   ├── prompts/
│   ├── skills/
│   └── workflow/
├── data/                        # 3 個範例 CSV + 說明
├── .github/                     # CI + Issue/PR 模板
├── papers/                      # 論文分析模板（佔位）
├── notes/                       # 學習筆記模板（佔位）
└── tools/                       # 計畫中的輔助工具（僅 README）
```

## 賽事-方法速查矩陣

| 賽題特徵 | 入口 | 現有內容 |
|---------|------|---------|
| 需要找最佳方案 | `models/optimization/` | [linear_programming.md](models/optimization/linear_programming.md)；`lp_solver.py`、`integer_programming.py`、`genetic_algorithm.py` |
| 需要排名/評分 | `models/evaluation/` | [ahp.md](models/evaluation/ahp.md)、[topsis.md](models/evaluation/topsis.md)；`entropy_weight.py`、`fuzzy_comprehensive.py` |
| 預測未來趨勢 | `models/prediction/` | [grey_prediction.md](models/prediction/grey_prediction.md)、[time_series.md](models/prediction/time_series.md)；`arima.py`、`lstm_predictor.py` |
| 分類/聚類 | `models/classification/` | 僅有分類索引；`svm_classifier.py`、`decision_tree.py`、`clustering.py`、`xgboost_lightgbm.py` |
| 物理/工程建模 | `models/differential/` | 僅有分類索引；`ode_solver.py`（尚無專項文件） |
| 政策評估/因果推斷 | `models/statistics/` | 僅有分類索引；`did.py`（尚無專項文件） |
| 不確定性/隨機問題 | `models/simulation/` | 僅有分類索引；`monte_carlo.py`、`system_dynamics.py` |
| 文字資料處理 | `models/classification/` | 僅有分類索引；`nlp_basics.py`、`clustering.py` |
| 金融資料 | `models/optimization/` + `models/statistics/` | `lp_solver.py`；[time_series.md](models/prediction/time_series.md)；`arima.py` |
| 需要 AI 輔助 | `ai-tools/` | [stage-prompts.md](ai-tools/prompts/stage-prompts.md)、[claude-skill.md](ai-tools/skills/claude-skill.md)、[ai-workflow.md](ai-tools/workflow/ai-workflow.md) |

## AI 輔助工具

各賽事對 AI 工具的規定依年份與賽事而異，使用前請查閱當屆官方規則。`ai-tools/` 目錄提供選用參考：
- **[分階段提示詞模板](ai-tools/prompts/stage-prompts.md)** — 選題、建模、程式碼與寫作階段的提示詞
- **[改寫 AI 生成文字](ai-tools/prompts/anti-ai-writing.md)** — 風格提示詞與 20 條檢查清單
- **[Claude Code Skill](ai-tools/skills/claude-skill.md)** — 數學建模工作的 Claude Code 技能設定
- **[AI 輔助全流程](ai-tools/workflow/ai-workflow.md)** — 96 小時時間線 + AI 檢查清單

`ai-tools/` 目錄是選用的。模型文件、可執行演算法、賽事指南、模板、範例
資料和測試均不呼叫 AI 服務，也不需要帳號或憑證。

## 賽事參考

| 梯隊 | 賽事 | 時間 | 核心題型 |
|------|------|------|---------|
| 1 | **MCM/ICM 美賽** | 1月底 | A連續 B離散 C大數據 D運籌 E環境 F政策 |
| 1 | **CUMCM 國賽** | 9月中 | A工程機理 B優化決策 C資料分析 |
| 1 | **華為盃 研賽** | 9月底 | 研究生級別，六大方向 |
| 2 | **MathorCup 媽媽盃** | 4月中 | 企業實際問題（阿里、滴滴等出題） |
| 2 | **統計建模大賽** | 5月 | 主題制，偏計量 DID/RDD/面板資料 |
| 2 | **電工盃** | 5月底 | 電力/能源方向，免費 |
| 2 | **深圳盃** | 7-8月 | 開放題，高難度 |
| 2 | **APMCM 亞太賽** | 11月 | 全英文，美賽模擬 |
| 專 | **泰迪盃** | 4月 | 大數據/資料探勘 |
| 專 | **大灣區盃** | 11月 | 金融數學建模 |

已有專項指南的賽事：MCM/ICM 美賽、CUMCM 國賽、MathorCup 媽媽盃、統計建模大賽；其餘賽事僅供參考。

## 使用指引

### 快速開始

1. **安裝依賴** → 只裝核心套件：`pip install numpy scipy pandas scikit-learn matplotlib`；`pip install -r requirements.txt` 會安裝全部選用依賴（含 TensorFlow、XGBoost）
2. **確定賽題類型** → 查閱上方速查矩陣定位模型目錄
3. **閱讀模型文件** → 現有文件涵蓋 AHP、TOPSIS、線性規劃、灰色預測和時間序列；各分類 README 標明哪些已寫文件、哪些尚無文件
4. **執行程式碼範例** → `algorithms/{python,matlab}/` 下有獨立可執行的實作
5. **套用論文模板** → `templates/latex/` 提供美賽/國賽論文模板

### 模型文件結構

每篇模型文件包含：
1. 模型原理（數學公式 + 直觀解釋）
2. 適用場景（賽事題型 + 典型賽題舉例）
3. 建模步驟（分步說明）
4. 程式碼位置與實作說明（Python + MATLAB）
5. 注意事項（優缺點、常見坑、調參建議）
6. 論文呈現建議（公式編號、圖表類型、結論寫法）
7. 參考資料

### 程式碼使用

```bash
# 安裝依賴
pip install -r requirements.txt

# 執行單一演算法範例
python algorithms/python/grey_model.py

# MATLAB 範例（在 MATLAB 中執行）
run('algorithms/matlab/grey_model.m')
```

每個文件包含 `if __name__ == '__main__':`（Python）或內建範例資料（MATLAB），可直接執行驗證。

### 開發指南

```bash
# 執行全部測試（74 個；未安裝 PuLP 時跳過選用的整數規劃測試）
pytest algorithms/python/tests/ -v

# 執行測試並產生覆蓋率報告
pip install pytest-cov
pytest algorithms/python/tests/ --cov=algorithms/python --cov-report=term-missing

# 程式碼風格檢查（僅提示；現有程式碼存在已知問題）
pip install ruff
ruff check algorithms/python/ --ignore E501,N802,N803
```

CI（GitHub Actions）在推送到 `master` 或 `main`、以及針對這兩個分支的 PR 時執行 `pytest` 和 Markdown 連結檢查。Ruff 命令帶 `|| true`，只提示、不阻斷建置。

## 模型分類總覽

### 優化與控制 — `models/optimization/`
**已寫文件：** 線性規劃。**已實作：** LP/ILP（`lp_solver.py`、`integer_programming.py`）、遺傳演算法、粒子群、模擬退火、Dijkstra/Floyd/Kruskal/Prim、博弈論。非線性規劃、動態規劃、多目標優化、排隊論、投資組合和排程優化目前只有索引，沒有專項文件或實作。

### 評價與決策 — `models/evaluation/`
**已寫文件：** AHP 和 TOPSIS。**已實作：** 除 AHP、TOPSIS 外，還有熵權法（`entropy_weight.py`）和模糊綜合評價（`fuzzy_comprehensive.py`）。灰色關聯、PCA、DEA、秩和比、因子分析和組合評價只出現在分類索引裡，沒有文件或程式碼。

### 預測與預報 — `models/prediction/`
**已寫文件：** 灰色預測和時間序列。**已實作：** 灰色模型（`grey_model.py`）、ARIMA（`arima.py`），以及需要 TensorFlow 的選用 LSTM 預測。迴歸、馬可夫預測、插值擬合、組合預測和其他神經網路變體只在索引中列出，沒有實作。

### 分類與判別 — `models/classification/`
尚無專項模型文件，分類 README 目前只作索引。**已實作：** SVM、隨機森林（`decision_tree.py`）、K-means/層次聚類/DBSCAN、XGBoost/LightGBM、TF-IDF 與 LDA 文字工具、貝氏 MCMC。一般決策樹、Fisher 判別、邏輯迴歸和 Stacking/Blending 集成只有索引，沒有對應檔案。

### 機理分析 — `models/differential/`
尚無專項模型文件，分類 README 目前只作索引。**已實作：** 一個 ODE 求解檔案（`ode_solver.py`），含 `solve_ivp` 封裝、手寫 RK4、相圖，以及 logistic 成長、Lotka-Volterra、SIR、SEIR 範例方程。PDE 數值解、專門的穩定性分析、擴散、量綱分析和運動學未實作。

### 統計與計量 — `models/statistics/`
尚無專項模型文件，分類 README 目前只作索引。**已實作：** 雙重差分（`did.py`）。面板資料、RDD、工具變數、中介/調節效應、SEM、空間計量、存活分析和合成控制只有索引，沒有程式碼。

### 模擬與仿真 — `models/simulation/`
尚無專項模型文件，分類 README 目前只作索引。**已實作：** 蒙地卡羅模擬和系統動力學。元胞自動機、Agent-Based 建模和 Bootstrap 只有索引，沒有程式碼。

### 通用輔助 — `models/auxiliary/`
尚無專項模型文件，分類 README 目前只作索引。**已實作：** 靈敏性分析（`sensitivity_analysis.py`）和基礎預處理（`normalize.py`：五種縮放、缺失值填充、IQR 異常值偵測）。特徵工程、相關性分析、穩健性/不確定性分析、PCA 和多重插補只有索引，沒有程式碼。

---

<div align="center">
  <a href="README.md">English</a> |
  <a href="README.zh-CN.md">简体中文</a> |
  <a href="README.zh-Hant.md">繁體中文</a> |
  <a href="README.ja.md">日本語</a>
</div>
