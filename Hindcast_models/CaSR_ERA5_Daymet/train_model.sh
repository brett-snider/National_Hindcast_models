#!/bin/bash

#SBATCH --job-name=train_model
#SBATCH --time=12:00:00
#SBATCH --account=nrc_const__gpu_a100
#SBATCH --partition=gpu_a100
#SBATCH --nodes=1
#SBATCH --ntasks=1
#SBATCH --ntasks-per-node=1        
#SBATCH --mem=50G                  
#SBATCH --gpus=1
#SBATCH --output=/CaSR_ERA5_Daymet/output_training.txt

# Load environment
source ~/.bashrc

# Run your Python script
python /CaSR_ERA5_Daymet/train_model.py