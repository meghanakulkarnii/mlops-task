import argparse
import logging
import yaml
import pandas as pd
import numpy as np
import time
import json

parser = argparse.ArgumentParser(description="ML Engineering Task")

parser.add_argument('--input', required=True)
parser.add_argument('--config', required=True)
parser.add_argument('--output', required=True)
parser.add_argument('--log-file', required=True)

args = parser.parse_args()

logging.basicConfig(
    filename=args.log_file,
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)

logging.info("Script started")
start_time = time.time()

with open(args.config, "r") as f:
    config = yaml.safe_load(f)

logging.info(f"Config loaded: {config}")

required_keys = ["seed", "window", "version"]

for key in required_keys:
    if key not in config:
        raise ValueError(f"Missing config key: {key}")

logging.info("Config validation passed")

# Set seed
np.random.seed(config["seed"])

with open(args.input, "r") as f:
    lines = f.readlines()

# Clean quotes
lines = [line.strip().strip('"') for line in lines]

# Split
header = lines[0].split(",")
data = [line.split(",") for line in lines[1:]]

df = pd.DataFrame(data, columns=header)

# Convert numeric columns
for col in df.columns:
    if col != "timestamp":
        df[col] = pd.to_numeric(df[col])

# Clean column names
df.columns = df.columns.str.strip().str.lower()

logging.info("CSV loaded and cleaned")

if df.empty:
    raise ValueError("Input CSV is empty")

if "close" not in df.columns:
    raise ValueError("Missing required column: 'close'")

logging.info(f"CSV validation passed. Rows: {len(df)}")

window = config["window"]

df["rolling_mean"] = df["close"].rolling(window=window).mean()
logging.info("Rolling mean calculated")

df = df.dropna()
logging.info("NaN values dropped")

df["signal"] = (df["close"] > df["rolling_mean"]).astype(int)
logging.info("Signal column created")


rows_processed = len(df)
signal_rate = df["signal"].mean()

latency_ms = int((time.time() - start_time) * 1000)

output = {
    "version": config["version"],
    "rows_processed": rows_processed,
    "metric": "signal_rate",
    "value": round(signal_rate, 4),
    "latency_ms": latency_ms,
    "seed": config["seed"],
    "status": "success"
}

with open(args.output, "w") as f:
    json.dump(output, f, indent=2)

print(json.dumps(output))
logging.info("Metrics written successfully")