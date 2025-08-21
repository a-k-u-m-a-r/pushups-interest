#!/bin/bash
# Exit immediately on error
set -e

source /opt/anaconda3/etc/profile.d/conda.sh
# Activate your environment (change "myenv" to your env name)
conda activate pushups

# Run your Python script
python /Users/akshaykumar/Code/Project/pushups-interest/term-display.py "$@"

# Deactivate environment (optional, good practice)
conda deactivate
