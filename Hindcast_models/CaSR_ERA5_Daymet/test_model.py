import os
from pathlib import Path
import torch
import pandas as pd
from neuralhydrology.utils.config import Config
from neuralhydrology.evaluation import get_tester
from neuralhydrology.nh_run import start_run, eval_run

# === Setup ===
BASE_DIR = Path("CaSR_ERA5_Daymet")
MODEL_NAMES = ["CASR_Daymet_ERA5_1", "CASR_Daymet_ERA5_2", "CASR_Daymet_ERA5_3"]
EVAL_EPOCH = 10

# Storage for all metrics
all_metrics = []

# === Loop through each model ===
for model_name in MODEL_NAMES:

    eval_run(run_dir=BASE_DIR / 'runs' / model_name, period="test")

#     # Load config
#     cfg = Config(BASE_DIR / 'runs' / model_name / "config.yml")
#     cfg.eval_epoch = EVAL_EPOCH
#     #cfg.device = "cuda" if torch.cuda.is_available() else "cpu"
#
#     # Run evaluation
#     tester = get_tester(cfg, run_dir=(BASE_DIR / 'runs' / model_name), period = 'test', init_model=True)
#     #tester = get_tester(cfg)
#
#     # Evaluate and get per-gauge metrics
#     df_metrics = tester.evaluate()
#     df_metrics["model_name"] = model_name
#     all_metrics.append(df_metrics)
#
#     # === Save per-timestep predictions as CSV ===
#     results = tester.test_results
#     df_preds = []
#     for basin, basin_results in results.items():
#         preds = basin_results["yhat"].squeeze()
#         obs = basin_results["y"].squeeze()
#         dates = basin_results["dates"]
#
#         df = pd.DataFrame({
#             "date": dates,
#             "gauge_id": basin,
#             "obs": obs,
#             "pred": preds
#         })
#         df["model_name"] = model_name
#         df_preds.append(df)
#
#     all_preds_df = pd.concat(df_preds, ignore_index=True)
#     all_preds_df.to_csv(BASE_DIR / f"{model_name}_predictions.csv", index=False)
#
#     print(f"Finished evaluating {model_name}")
#
# # === Combine and Save All Metrics ===
# combined_metrics = pd.concat(all_metrics, ignore_index=True)
# combined_metrics.to_csv(BASE_DIR / f"casr_daymet_era5_metrics.csv", index=False)
#
# print("All model metrics and predictions saved.")
