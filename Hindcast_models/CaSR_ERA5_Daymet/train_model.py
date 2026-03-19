from neuralhydrology.evaluation import metrics
from neuralhydrology.nh_run import start_run, eval_run
import torch

import os

from pathlib import Path


os.chdir("Hindcast_models/CaSR_ERA5_Daymet/")


start_run(config_file=Path("Hindcast_models/CaSR_ERA5_Daymet/config1.yml"))
