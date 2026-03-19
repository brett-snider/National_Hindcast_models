import argparse
from pathlib import Path
import os

import torch
from neuralhydrology.nh_run import start_run, eval_run
from neuralhydrology.evaluation import metrics

def parse_args():
    parser = argparse.ArgumentParser()
    parser.add_argument('--config', type=str, required=True, help='Path to config YAML')
    parser.add_argument('--log_output', type=str, required=True, help='Path to results .txt file')
    return parser.parse_args()

def main():
    args = parse_args()
    config_path = Path(args.config)
    log_path = Path(args.log_output)

    # Set working directory if needed
    os.chdir("Hindcast_models/Daymet/")

    # === Start training ===
    print(f"?? Starting training with config: {config_path}")
    start_run(config_file=config_path)

    # === Evaluate model ===
    print(f"?? Evaluating model from: {config_path}")
    results = eval_run(config_file=config_path)

    # Extract best validation NSE (or KGE, etc.)
    best_score = results['validation']['NSE']['overall']
    log_line = f"{config_path.name}, NSE: {best_score:.4f}"

    # Append to output file
    with open(log_path, 'a') as f:
        f.write(log_line + "\n")

    print(f"? Logged: {log_line}")

if __name__ == "__main__":
    main()
