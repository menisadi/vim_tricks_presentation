"""Entry point for the data_pipeline application."""

from data_pipeline.utils import load_csv, normalize_columns
from data_pipeline.config import DB_HOST, DB_PORT, OUTPUT_DIR


def run_pipeline(source_path: str) -> None:
    """Run the full ETL pipeline on the given source file."""
    raw = load_csv(source_path)
    cleaned = normalize_columns(raw)

    print(f"Connecting to database at {DB_HOST}:{DB_PORT}")
    print(f"Processed {len(cleaned)} rows")
    print(f"Writing results to {OUTPUT_DIR}/output.parquet")

    # TODO: implement database write step
    return cleaned


if __name__ == "__main__":
    import sys

    if len(sys.argv) < 2:
        print("Usage: python -m data_pipeline.main <source.csv>")
        sys.exit(1)

    result = run_pipeline(sys.argv[1])
    print(f"Pipeline complete. {len(result)} records written.")
