# Project Structure

```
eda-titanic/
├── src/                    # Pipeline source code
│   ├── main.py             # CLI orchestrator
│   ├── loader.py           # CSV load + schema check
│   ├── profiler.py         # Column-level profile
│   ├── cleaner.py          # Impute + engineer features
│   ├── analyzer.py         # Charts + statistical tests
│   ├── reporter.py         # HTML/JSON report generation
│   └── config.py           # Paths + constants
├── notebooks/              # Interactive walkthrough
├── data/                   # Raw dataset(s)
├── outputs/                # Generated on each run (git-ignored)
├── tests/                  # pytest suite
├── docs/                   # Extended documentation
└── .github/workflows/      # CI pipeline
```

## Flow
1. `main.py` parses CLI args → constructs `Paths`.
2. `loader.load_dataset` → validated DataFrame.
3. `profiler.profile_dataframe` → column-level dict.
4. `cleaner.clean_dataframe` → impute + engineer features.
5. `analyzer.generate_charts` → writes PNGs.
6. `analyzer.run_statistical_tests` → dict of test results.
7. `reporter.render_report` → HTML + JSON.
