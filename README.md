# ML Engineering Task
## Overview
This project implements a CLI-based data pipeline that:

* Loads and validates input data
* Computes rolling mean on time-series data
* Generates signals
* Outputs structured metrics in JSON format

## Features

* Config-driven pipeline (`config.yaml`)
* Robust CSV parsing (handles malformed data)
* Logging for observability (`run.log`)
* Error handling with structured output
* Dockerized for reproducibility

## How to Run
### Locally

```bash
python run.py --input data.csv --config config.yaml --output metrics.json --log-file run.log
```

### Using Docker

```bash
docker build -t mlops-task .
docker run --rm mlops-task
```

## Output Example

```json
{
  "version": "v1",
  "rows_processed": 9996,
  "metric": "signal_rate",
  "value": 0.4991,
  "latency_ms": 65,
  "seed": 42,
  "status": "success"
}
```

## Approach

* Cleaned malformed CSV input by preprocessing quoted rows
* Computed rolling mean using a configurable window
* Generated binary signal based on comparison with rolling mean
* Ensured reproducibility via config and seed
* Measured end-to-end latency

## Requirements

* Python 3.9+
* pandas
* numpy
* pyyaml

## Docker Notes

Dockerfile is included for containerized execution to ensure environment consistency.
