#!/bin/bash

echo "RUN_ID: $1"

# Required argument
RUN_ID=$1
shift

# Optional arguments
MODEL_NAME=${1:-}

echo "  Override API: $API_BASE"
echo "  Override Model: $MODEL_NAME"
sweagent run-batch \
    --config config/250225_anthropic_search.yaml \
    --num_workers 10 \
    --instances.type swe_bench \
    --instances.subset lite \
    --instances.split test \
    --instances.slice :100 \
    --instances.shuffle=False \
    --output_dir="trajectories/ethans/$RUN_ID" \
    --agent.model.name $MODEL_NAME \
    --agent.model.api_base $AZURE_API_BASE \
    --agent.model.api_key $AZURE_API_KEY \
    # --output_dir="/weka/oe-adapt-default/ethans/swe-agent/call_paths/"

cd analysis && bash traj_runner.sh ../trajectories/ethans/$RUN_ID
cd ..