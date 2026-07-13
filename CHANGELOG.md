# Changelog

All notable changes to this project are documented here. Format based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/).

## [1.0.0] - 2025-06-28
### Added
- Initial public release of the EDA pipeline.
- Modular architecture: loader, profiler, cleaner, analyzer, reporter.
- 10 auto-generated charts.
- Chi-square and Welch's t-tests.
- HTML report with embedded figures and JSON summary.
- Unit test suite covering loader, cleaner, and analyzer.
- Jupyter walkthrough notebook.
- GitHub Actions CI (lint + tests).

## [0.3.0] - 2025-06-24
### Added
- Feature engineering: FamilySize, IsAlone, Title, AgeBand, FareBand.
- Stratified median imputation for Age.

## [0.2.0] - 2025-06-20
### Added
- Chart generation via seaborn.
- Correlation heatmap.

## [0.1.0] - 2025-06-15
### Added
- Project skeleton, requirements, and CSV loader.
