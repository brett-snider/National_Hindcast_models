#!/bin/bash

#SBATCH --time=6:00:00
#SBATCH --account=nrc_const__gpu_v100
#SBATCH --partition=gpu_v100
#SBATCH --gpus=1
#SBATCH --nodes=1
#SBATCH --ntasks=1
#SBATCH --mem=50G
#SBATCH --output=Hindcast_models/CaSR_ERA5_Daymet/log.out

# === Setup ===
source ~/.bashrc

# === Run training ===
python Hindcast_models/CaSR_ERA5_Daymet/test_model.py 