import os
from pathlib import Path
import torch
import pandas as pd
from neuralhydrology.utils.config import Config
from neuralhydrology.evaluation import get_tester
from neuralhydrology.nh_run import start_run, eval_run

# === Setup ===
BASE_DIR = Path("Hindcast_models/Daymet")
MODEL_NAMES = ["Daymet_1", "Daymet_2", "Daymet_3"]

# Storage for all metrics
all_metrics = []

# === Loop through each model ===
for model_name in MODEL_NAMES:

    eval_run(run_dir=BASE_DIR / 'runs' / model_name, period="test")
