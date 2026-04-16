# data_pipeline

A small ETL pipeline that reads CSV files, normalizes column names,
and writes the results to a database or output file.

## Usage

```bash
python -m data_pipeline.main data/input.csv
```

## Configuration

Set these environment variables to override defaults:

| Variable                    | Default     | Description        |
|-----------------------------|-------------|--------------------|
| DATA_PIPELINE_DB_HOST       | localhost   | Database host      |
| DATA_PIPELINE_DB_PORT       | 5432        | Database port      |
| DATA_PIPELINE_DB_NAME       | analytics   | Database name      |
| DATA_PIPELINE_OUTPUT        | ./output    | Output directory   |
| DATA_PIPELINE_LOG_LEVEL     | INFO        | Logging verbosity  |

## Project Structure

```
data_pipeline/
  main.py      - entry point and orchestration
  utils.py     - CSV loading, normalization, reporting
  config.py    - environment-based configuration
```
