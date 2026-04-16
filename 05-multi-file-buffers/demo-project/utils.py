"""Utility functions for the data_pipeline application."""

import csv
from pathlib import Path
from typing import Any

from data_pipeline.config import ENCODING, DELIMITER


def load_csv(filepath: str) -> list[dict[str, Any]]:
    """Load a CSV file and return rows as a list of dicts."""
    path = Path(filepath)
    if not path.exists():
        raise FileNotFoundError(f"Source file not found: {filepath}")

    with open(path, encoding=ENCODING, newline="") as fh:
        reader = csv.DictReader(fh, delimiter=DELIMITER)
        return list(reader)


def normalize_columns(rows: list[dict[str, Any]]) -> list[dict[str, Any]]:
    """Strip whitespace and lowercase all column names."""
    normalized = []
    for row in rows:
        clean = {k.strip().lower(): v.strip() for k, v in row.items()}
        normalized.append(clean)
    return normalized


def write_report(rows: list[dict[str, Any]], dest: str) -> None:
    """Write processed rows to a report file."""
    if not rows:
        raise ValueError("Cannot write empty report")

    path = Path(dest)
    path.parent.mkdir(parents=True, exist_ok=True)

    fieldnames = list(rows[0].keys())
    with open(path, "w", encoding=ENCODING, newline="") as fh:
        writer = csv.DictWriter(fh, fieldnames=fieldnames, delimiter=DELIMITER)
        writer.writeheader()
        writer.writerows(rows)
    print(f"Report written to {path}")
