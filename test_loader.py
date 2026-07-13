"""Central configuration for the EDA pipeline."""
from __future__ import annotations
from dataclasses import dataclass, field
from pathlib import Path

RANDOM_SEED = 42

EXPECTED_COLUMNS = [
    "PassengerId", "Survived", "Pclass", "Name", "Sex", "Age",
    "SibSp", "Parch", "Ticket", "Fare", "Cabin", "Embarked",
]

NUMERIC_COLUMNS = ["Age", "SibSp", "Parch", "Fare", "FamilySize"]
CATEGORICAL_COLUMNS = ["Sex", "Pclass", "Embarked", "Title", "AgeBand", "FareBand"]


@dataclass
class Paths:
    input_csv: Path
    output_dir: Path
    figures_dir: Path = field(init=False)
    report_html: Path = field(init=False)
    summary_json: Path = field(init=False)

    def __post_init__(self) -> None:
        self.figures_dir = self.output_dir / "figures"
        self.report_html = self.output_dir / "report.html"
        self.summary_json = self.output_dir / "summary.json"
        self.figures_dir.mkdir(parents=True, exist_ok=True)
