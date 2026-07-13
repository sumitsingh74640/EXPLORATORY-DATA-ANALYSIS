<div align="center">

# 📊 Exploratory Data Analysis (EDA) — Titanic Dataset

**An advanced, production-quality EDA pipeline built as a CODTECH Summer Internship project.**

![Python](https://img.shields.io/badge/Python-3.10+-blue?logo=python&logoColor=white)
![Pandas](https://img.shields.io/badge/Pandas-2.x-150458?logo=pandas&logoColor=white)
![Seaborn](https://img.shields.io/badge/Seaborn-0.13-4C72B0)
![License](https://img.shields.io/badge/License-MIT-green)
![Status](https://img.shields.io/badge/Status-Production--Ready-brightgreen)

</div>

---

## 👤 Author

**Author:** Sumit Kumar
**Intern ID:** CITS3958
**B.Tech Student — CODTECH Summer Internship**

---

## 📌 Project Description

This project delivers a **complete Exploratory Data Analysis pipeline** on the classic Titanic passenger dataset. It goes well beyond a single notebook: the code is modular, reusable, tested, and produces a polished HTML report with charts, statistics, and insights.

The goal is to demonstrate the full EDA workflow a data scientist would run on any new tabular dataset:

1. Ingest and validate raw data
2. Profile every column (dtype, nulls, cardinality, distribution)
3. Clean, impute, and engineer features
4. Perform univariate, bivariate, and multivariate analysis
5. Test hypotheses with proper statistical tests
6. Export charts, a machine-readable JSON summary, and a human-readable HTML report

---

## ✨ Features

- **Modular pipeline** — each stage (`load → profile → clean → analyze → report`) is an independent module
- **Auto-generated data profile** — dtypes, missing %, unique counts, skewness, outliers
- **20+ publication-quality charts** — histograms, KDEs, boxplots, correlation heatmap, survival breakdowns
- **Statistical hypothesis testing** — chi-square (categorical) and t-tests (numeric)
- **HTML report** — self-contained, shareable, generated on every run
- **JSON summary** — machine-readable metrics for downstream tooling
- **CLI entry point** — `python -m src.main --input data/titanic.csv --output outputs/`
- **Unit tested** — `pytest` covers loading, cleaning, and stats modules
- **Reproducible** — pinned `requirements.txt`, deterministic seeds
- **CI ready** — GitHub Actions workflow for lint + tests

---

## 🧰 Tech Stack

| Layer         | Tool                              |
| ------------- | --------------------------------- |
| Language      | Python 3.10+                      |
| Data          | pandas, numpy                     |
| Visualization | matplotlib, seaborn               |
| Statistics    | scipy                             |
| Reporting     | Jinja2 (HTML templating)          |
| Notebook      | Jupyter                           |
| Testing       | pytest                            |
| Lint / Format | ruff, black                       |
| CI            | GitHub Actions                    |

---

## 🏗️ Architecture

```text
             ┌──────────────┐
raw CSV ───▶│  loader.py   │──▶ validated DataFrame
             └──────────────┘
                    │
                    ▼
             ┌──────────────┐
             │  profiler.py │──▶ column-level profile (dict)
             └──────────────┘
                    │
                    ▼
             ┌──────────────┐
             │  cleaner.py  │──▶ cleaned + feature-engineered DataFrame
             └──────────────┘
                    │
                    ▼
             ┌──────────────┐
             │  analyzer.py │──▶ charts (PNG) + stats (dict)
             └──────────────┘
                    │
                    ▼
             ┌──────────────┐
             │  reporter.py │──▶ report.html + summary.json
             └──────────────┘
```

---

## 📁 Folder Structure

```
eda-titanic/
├── src/
│   ├── __init__.py
│   ├── main.py            # CLI entry point — orchestrates the pipeline
│   ├── loader.py          # CSV ingestion + schema validation
│   ├── profiler.py        # Column-level statistical profile
│   ├── cleaner.py         # Missing-value handling + feature engineering
│   ├── analyzer.py        # Charts + hypothesis tests
│   ├── reporter.py        # HTML + JSON report generation
│   └── config.py          # Central configuration
├── notebooks/
│   └── 01_titanic_eda.ipynb   # Interactive walkthrough
├── data/
│   └── titanic.csv        # Sample input dataset
├── outputs/
│   ├── figures/           # Generated PNG charts
│   ├── report.html        # Final HTML report
│   └── summary.json       # Machine-readable summary
├── tests/
│   ├── test_loader.py
│   ├── test_cleaner.py
│   └── test_analyzer.py
├── docs/
│   ├── ARCHITECTURE.md
│   ├── METHODOLOGY.md
│   └── FINDINGS.md
├── screenshots/           # Report screenshots for the README
├── .github/workflows/ci.yml
├── requirements.txt
├── LICENSE
├── CHANGELOG.md
├── CONTRIBUTING.md
├── CODE_OF_CONDUCT.md
├── SECURITY.md
├── ROADMAP.md
├── PROJECT_STRUCTURE.md
└── README.md
```

---

## ⚙️ Installation

```bash
# 1. Clone the repository
git clone https://github.com/nikunj-joshi-eth/eda-titanic.git
cd eda-titanic

# 2. Create a virtual environment
python -m venv .venv
source .venv/bin/activate      # on Windows: .venv\Scripts\activate

# 3. Install dependencies
pip install -r requirements.txt
```

---

## 🚀 Usage

### Run the full pipeline (CLI)

```bash
python -m src.main --input data/titanic.csv --output outputs/
```

Outputs written:
- `outputs/figures/*.png` — all charts
- `outputs/summary.json` — metrics
- `outputs/report.html` — open in any browser

### Explore interactively

```bash
jupyter notebook notebooks/01_titanic_eda.ipynb
```

### Run tests

```bash
pytest -v
```

---

## 🖼️ Screenshots

Charts are generated to `outputs/figures/` on every run. Representative examples:

- `survival_by_class.png` — Survival rate stratified by passenger class
- `age_distribution.png` — KDE of passenger ages, split by survival
- `correlation_heatmap.png` — Pearson correlations across numeric features
- `fare_boxplot.png` — Fare distribution per class with outliers

See `docs/FINDINGS.md` for the full narrative interpretation.

---

## 🔬 Working / Methodology

1. **Load & validate** — ensure expected columns and dtypes.
2. **Profile** — per-column stats: nulls %, unique count, min/max/mean, skew.
3. **Clean**:
   - Impute `Age` with median stratified by `Pclass` + `Sex`.
   - Impute `Embarked` with mode.
   - Drop `Cabin` (77% missing) but engineer `HasCabin` indicator.
4. **Feature engineer**:
   - `FamilySize = SibSp + Parch + 1`
   - `IsAlone = FamilySize == 1`
   - `Title` extracted from `Name`
   - `AgeBand`, `FareBand` (quantile bins)
5. **Analyze**:
   - Univariate: distributions of every feature.
   - Bivariate: survival vs each feature.
   - Multivariate: correlation heatmap + facet grids.
6. **Test**:
   - Chi-square: `Sex`, `Pclass`, `Embarked` vs `Survived`.
   - Welch's t-test: `Age`, `Fare` across survival groups.
7. **Report** — templated HTML with all figures embedded.

Full details in [`docs/METHODOLOGY.md`](docs/METHODOLOGY.md).

---

## 📤 Output / Example

Excerpt from `outputs/summary.json`:

```json
{
  "rows": 891,
  "columns": 12,
  "missing_pct": { "Age": 19.87, "Cabin": 77.10, "Embarked": 0.22 },
  "survival_rate": 0.3838,
  "tests": {
    "sex_vs_survived": { "chi2": 260.72, "p_value": 1.2e-58 },
    "class_vs_survived": { "chi2": 102.89, "p_value": 4.5e-23 }
  }
}
```

Key findings (see `docs/FINDINGS.md`):
- Sex is the strongest predictor of survival (74% female vs 19% male).
- 1st-class passengers survived at 63%, 3rd-class at 24%.
- Children under 10 had markedly higher survival.
- Fare correlates with survival (r ≈ 0.26), driven largely by class.

---

## 🔮 Future Improvements

- Add automated data drift detection between two dataset versions
- Plug in `ydata-profiling` for a second-opinion report
- Interactive charts via Plotly + Dash dashboard
- Docker image for one-command reproducibility
- Extend pipeline to be **dataset-agnostic** via a config file

---

## 🧪 Testing

```bash
pytest -v --cov=src
```

Covers:
- CSV loading with malformed input
- Missing-value imputation invariants
- Statistical test outputs on synthetic data
- Report generation smoke test

---

## 📄 License

Distributed under the MIT License. See [`LICENSE`](LICENSE).

---

## 🙏 Acknowledgements

- **CODTECH IT Solutions** — Summer Internship program
- **Kaggle** — Titanic dataset
- The open-source maintainers of pandas, seaborn, and scipy

---

## 📚 References

- Kaggle Titanic: <https://www.kaggle.com/c/titanic>
- pandas docs: <https://pandas.pydata.org/docs/>
- seaborn gallery: <https://seaborn.pydata.org/examples/>
- "Python for Data Analysis" — Wes McKinney

---

## 👤 Author

**Sumit Kumar**
B.Tech Student
**Intern ID:** CITS3958
CODTECH IT Solutions — Summer Internship
