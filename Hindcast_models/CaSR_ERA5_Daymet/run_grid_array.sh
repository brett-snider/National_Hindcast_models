#!/bin/bash

#SBATCH --time=72:00:00
#SBATCH --account=nrc_const__gpu_v100
#SBATCH --partition=gpu_v100
#SBATCH --gpus=1
#SBATCH --nodes=1
#SBATCH --ntasks=1
#SBATCH --mem=50G
#SBATCH --array=0-2
#SBATCH --output=Hindcast_models/CaSR_ERA5_Daymet/logs/log_search2_%A_%a.out

# === Setup ===
source ~/.bashrc

# Configs directory (update this if you move the files)
CONFIG_DIR="Hindcast_models/CaSR_ERA5_Daymet/configs"
LOG_FILE=""

# Construct config filename based on array task ID
CONFIG_NAME=$(printf "config_%d.yml" $SLURM_ARRAY_TASK_ID)

# === Run training ===
python Hindcast_models/CaSR_ERA5_Daymet/model_train.py \
  --config "$CONFIG_DIR/$CONFIG_NAME" \
  --log_output "$LOG_FILE"