"""CSV ingestion + schema validation."""
from __future__ import annotations
from pathlib import Path
import pandas as pd
from .config import EXPECTED_COLUMNS


class SchemaError(ValueError):
    """Raised when the input CSV does not match the expected schema."""


def load_dataset(path: str | Path) -> pd.DataFrame:
    """Load the Titanic CSV and validate its schema.

    Parameters
    ----------
    path : str | Path
        Path to the input CSV file.

    Returns
    -------
    pd.DataFrame
        Validated raw dataframe.
    """
    path = Path(path)
    if not path.exists():
        raise FileNotFoundError(f"Input file not found: {path}")

    df = pd.read_csv(path)
    missing = set(EXPECTED_COLUMNS) - set(df.columns)
    if missing:
        raise SchemaError(f"Missing expected columns: {sorted(missing)}")
    return df
