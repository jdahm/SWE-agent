#!/bin/bash

echo "RUN_ID: $1"

# Required argument
RUN_ID=$1
shift

# Optional arguments
API_BASE=${1:-}
MODEL_NAME=${2:-}

echo "  Override API: $API_BASE"
echo "  Override Model: $MODEL_NAME"
sweagent run-batch \
    --config config/250225_anthropic_search.yaml \
    --num_workers 1 \
    --instances.type swe_bench \
    --instances.subset lite \
    --instances.split test \
    --instances.slice :100 \
    --instances.shuffle=False \
    --output_dir="trajectories/ethans/$RUN_ID"
    # --output_dir="/weka/oe-adapt-default/ethans/swe-agent/call_paths/"

cd analysis && bash traj_runner.sh ../trajectories/ethans/$RUN_ID
cd ..