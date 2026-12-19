**Language:** [English](README.md) | [简体中文](README.zh-CN.md) | [繁體中文](README.zh-Hant.md) | [日本語](README.ja.md)

# 数学モデリングコンテスト知識ベース

数学モデリングコンテスト向けの知識ベースです。数学モデルと実行可能なコードを中心に、論文作成を補助として、Python と MATLAB の両方を扱います。

<p align="center">
  <img src="docs/structure.svg" alt="構成：完成済みモデル文書 5 件、索引のみのカテゴリ 5 件、実行可能スクリプト 37 本、テスト 74 件、コンテストガイド、テンプレート、任意の AI ツール、CI チェック" width="100%">
</p>
<p align="center"><sub>完成済みのモデル文書 5 件、索引のみのカテゴリ 5 件、独立スクリプト 37 本、テスト 74 件。</sub></p>

## ディレクトリ構成

```
MCM-Resource/
├── README.md                    ← ここ
├── requirements.txt             # Python 依存関係（コア + オプション）
├── pyproject.toml               # pytest + ruff + coverage 設定
├── pyrightconfig.json           # 型チェック設定
├── models/                      # モデル索引と実際に存在するモデル文書
│   ├── evaluation/              # ahp.md、topsis.md
│   ├── optimization/            # linear_programming.md
│   ├── prediction/              # grey_prediction.md、time_series.md
│   ├── classification/          # カテゴリ索引のみ
│   ├── differential/            # カテゴリ索引のみ
│   ├── statistics/              # カテゴリ索引のみ
│   ├── simulation/              # カテゴリ索引のみ
│   └── auxiliary/               # カテゴリ索引のみ
├── algorithms/                  # 実行可能コード
│   ├── python/                  # 独立実行できる 29 本のスクリプト
│   │   └── tests/               # pytest テスト（74 件）
│   └── matlab/                  # 独立実行できる 8 本のスクリプト
├── competitions/                # コンテスト別ガイド 4 本
├── templates/
│   ├── latex/mcm_template.tex
│   └── python/                  # データ処理・可視化テンプレート
├── ai-tools/                    # オプションの AI プロンプト、Skill ガイド、ワークフロー
│   ├── prompts/
│   ├── skills/
│   └── workflow/
├── data/                        # サンプル CSV 3 件 + 説明
├── .github/                     # CI + Issue/PR テンプレート
├── papers/                      # 論文分析テンプレート（プレースホルダー）
├── notes/                       # 学習ノートテンプレート（プレースホルダー）
└── tools/                       # 計画中の補助ツール（README のみ）
```

## コンテスト-手法クイックリファレンス表

| 問題の特徴 | 入口 | 利用できる内容 |
|-----------|------|----------------|
| 最適解を求める | `models/optimization/` | [linear_programming.md](models/optimization/linear_programming.md)；`lp_solver.py`、`integer_programming.py`、`genetic_algorithm.py` |
| ランキング/スコアリング | `models/evaluation/` | [ahp.md](models/evaluation/ahp.md)、[topsis.md](models/evaluation/topsis.md)；`entropy_weight.py`、`fuzzy_comprehensive.py` |
| 将来予測 | `models/prediction/` | [grey_prediction.md](models/prediction/grey_prediction.md)、[time_series.md](models/prediction/time_series.md)；`arima.py`、`lstm_predictor.py` |
| 分類/クラスタリング | `models/classification/` | カテゴリ索引のみ；`svm_classifier.py`、`decision_tree.py`、`clustering.py`、`xgboost_lightgbm.py` |
| 物理/工学的モデリング | `models/differential/` | カテゴリ索引のみ；`ode_solver.py`（専用文書は未作成） |
| 政策評価/因果推論 | `models/statistics/` | カテゴリ索引のみ；`did.py`（専用文書は未作成） |
| 不確実性/確率的問題 | `models/simulation/` | カテゴリ索引のみ；`monte_carlo.py`、`system_dynamics.py` |
| テキストデータ処理 | `models/classification/` | カテゴリ索引のみ；`nlp_basics.py`、`clustering.py` |
| 金融データ | `models/optimization/` + `models/statistics/` | `lp_solver.py`；[time_series.md](models/prediction/time_series.md)；`arima.py` |
| AI 活用が必要 | `ai-tools/` | [stage-prompts.md](ai-tools/prompts/stage-prompts.md)、[claude-skill.md](ai-tools/skills/claude-skill.md)、[ai-workflow.md](ai-tools/workflow/ai-workflow.md) |

## AI 活用ツール

各コンテストの AI ツールに関する規定は年・大会ごとに異なります。利用前に当該年度の公式ルールを確認してください。`ai-tools/` ディレクトリは任意の参考資料です：
- **[段階別プロンプトテンプレート](ai-tools/prompts/stage-prompts.md)** — テーマ選定、モデリング、コーディング、執筆の各段階向けプロンプト
- **[AI 生成文の書き直し](ai-tools/prompts/anti-ai-writing.md)** — 文体調整用プロンプトと 20 項目のチェックリスト
- **[Claude Code Skill](ai-tools/skills/claude-skill.md)** — 数学モデリング用の Claude Code スキル設定
- **[AI活用フルワークフロー](ai-tools/workflow/ai-workflow.md)** — 96時間タイムライン + AI チェックリスト

`ai-tools/` ディレクトリはオプションです。モデル文書、実行可能なアルゴリズム、
コンテストガイド、テンプレート、サンプルデータ、テストは AI サービス、アカウント、
認証情報なしで利用できます。

## コンテスト参考

| ティア | コンテスト | 時期 | 主要問題タイプ |
|-------|-----------|------|--------------|
| 1 | **MCM/ICM（米国数学モデリングコンテスト）** | 1月下旬 | A連続 B離散 Cビッグデータ Dオペレーションズ E環境 F政策 |
| 1 | **CUMCM（中国全国数学モデリングコンテスト）** | 9月中旬 | A工学的メカニズム B最適化意思決定 Cデータ分析 |
| 1 | **華為杯（大学院生コンテスト）** | 9月下旬 | 大学院レベル、6分野 |
| 2 | **MathorCup** | 4月中旬 | 企業の実問題（Alibaba、DiDi等が出題） |
| 2 | **統計モデリングコンテスト** | 5月 | テーマ制、計量経済学中心 DID/RDD/パネルデータ |
| 2 | **電工杯** | 5月下旬 | 電力/エネルギー分野、無料 |
| 2 | **深圳杯** | 7-8月 | 自由課題、高難易度 |
| 2 | **APMCM（アジア太平洋）** | 11月 | 完全英語、MCM模擬 |
| 専 | **泰迪杯** | 4月 | ビッグデータ/データマイニング |
| 専 | **大湾区杯** | 11月 | 金融数学モデリング |

詳細ガイドがあるのは MCM/ICM、CUMCM、MathorCup、統計モデリングコンテストです。その他のコンテストは参考情報として掲載しています。

## 利用ガイド

### クイックスタート

1. **依存関係をインストール** → コア構成のみなら `pip install numpy scipy pandas scikit-learn matplotlib`；`pip install -r requirements.txt` は TensorFlow や XGBoost を含むすべてのオプション依存をインストールします
2. **問題タイプを特定** → 上記クイックリファレンス表でモデルディレクトリを特定
3. **モデル文書を読む** → 文書があるのは AHP、TOPSIS、線形計画法、グレイ予測、時系列のみです。各カテゴリの README に、文書があるものとないものが記載されています
4. **コード例を実行** → `algorithms/{python,matlab}/` に独立実行可能な実装
5. **論文テンプレートを適用** → `templates/latex/` に MCM/CUMCM 論文テンプレート

### モデル文書構成

各モデル文書の内容：
1. モデル原理（数式 + 直感的説明）
2. 適用シナリオ（コンテスト問題タイプ + 典型的な問題例）
3. モデリング手順（段階的説明）
4. コードの場所と実装メモ（Python + MATLAB）
5. 注意事項（長所・短所、よくある落とし穴、パラメータ調整のアドバイス）
6. 論文作成の提案（式番号、図表タイプ、結論の書き方）
7. 参考資料

### コードの使用

```bash
# 依存関係をインストール
pip install -r requirements.txt

# 単一アルゴリズムの例を実行
python algorithms/python/grey_model.py

# MATLAB 例（MATLAB 上で実行）
run('algorithms/matlab/grey_model.m')
```

各ファイルには `if __name__ == '__main__':`（Python）または組み込みサンプルデータ（MATLAB）が含まれており、直接実行して検証できます。

### 開発ガイド

```bash
# 全テストを実行（74 件。PuLP 未導入時はオプションの整数計画テストをスキップ）
pytest algorithms/python/tests/ -v

# カバレッジレポート付きでテストを実行
pip install pytest-cov
pytest algorithms/python/tests/ --cov=algorithms/python --cov-report=term-missing

# コードスタイルチェック（参考情報。既存コードには既知の問題があります）
pip install ruff
ruff check algorithms/python/ --ignore E501,N802,N803
```

CI（GitHub Actions）は `master` または `main` への push、およびこれらのブランチへの PR で `pytest` と Markdown リンクチェックを実行します。Ruff は `|| true` 付きで実行され、指摘はビルドを失敗させません。

## モデル分類概要

### 最適化と制御 — `models/optimization/`
**文書あり：** 線形計画法。**実装あり：** LP/ILP（`lp_solver.py`、`integer_programming.py`）、遺伝的アルゴリズム、粒子群最適化、シミュレーテッドアニーリング、Dijkstra/Floyd/Kruskal/Prim、ゲーム理論。非線形計画法、動的計画法、多目的最適化、待ち行列理論、ポートフォリオ最適化、スケジューリング最適化は索引のみで、専用文書も実装もありません。

### 評価と意思決定 — `models/evaluation/`
**文書あり：** AHP と TOPSIS。**実装あり：** AHP、TOPSIS に加え、エントロピー重み法（`entropy_weight.py`）とファジィ総合評価（`fuzzy_comprehensive.py`）。グレイ関連分析、PCA、DEA、順位和比法、因子分析、組合せ評価は索引のみで、文書もコードもありません。

### 予測と予報 — `models/prediction/`
**文書あり：** グレイ予測と時系列分析。**実装あり：** グレイモデル（`grey_model.py`）、ARIMA（`arima.py`）、TensorFlow が必要なオプションの LSTM 予測。回帰、マルコフ予測、補間・近似、組合せ予測、その他のニューラルネットワーク変種は索引のみで実装されていません。

### 分類と判別 — `models/classification/`
専用のモデル文書は未作成で、カテゴリ README が索引です。**実装あり：** SVM、ランダムフォレスト（`decision_tree.py`）、K-means/階層クラスタリング/DBSCAN、XGBoost/LightGBM、TF-IDF と LDA のテキスト処理、ベイズ MCMC。単体の決定木、Fisher 判別、ロジスティック回帰、Stacking/Blending アンサンブルは索引のみで対応ファイルがありません。

### メカニズム分析 — `models/differential/`
専用のモデル文書は未作成で、カテゴリ README が索引です。**実装あり：** ODE ソルバーファイル 1 本（`ode_solver.py`）。`solve_ivp` ラッパー、手書き RK4、相図、および logistic 成長・Lotka-Volterra・SIR・SEIR の例題方程式を含みます。PDE 数値解法、専用の安定性分析、拡散、次元解析、運動学は実装されていません。

### 統計と計量経済 — `models/statistics/`
専用のモデル文書は未作成で、カテゴリ README が索引です。**実装あり：** 差分の差分法（`did.py`）。パネルデータ、RDD、操作変数法、媒介/調整効果、SEM、空間計量経済学、生存時間分析、合成コントロール法は索引のみでコードがありません。

### シミュレーション — `models/simulation/`
専用のモデル文書は未作成で、カテゴリ README が索引です。**実装あり：** モンテカルロシミュレーションとシステムダイナミクス。セルオートマトン、エージェントベースモデリング、Bootstrap は索引のみでコードがありません。

### 汎用補助 — `models/auxiliary/`
専用のモデル文書は未作成で、カテゴリ README が索引です。**実装あり：** 感度分析（`sensitivity_analysis.py`）と基礎前処理（`normalize.py`：5 種類のスケーリング、欠損値補完、IQR 外れ値検出）。特徴量エンジニアリング、相関分析、ロバスト性/不確実性分析、PCA、多重補完は索引のみでコードがありません。

---

<div align="center">
  <a href="README.md">English</a> |
  <a href="README.zh-CN.md">简体中文</a> |
  <a href="README.zh-Hant.md">繁體中文</a> |
  <a href="README.ja.md">日本語</a>
</div>
