#!/bin/bash

echo "Directory: $1"
echo "Model Name: $2"

sweagent run-batch \
    --config config/250225_anthropic_call_connect.yaml \
    --num_workers 32 \
    --instances.type swe_bench \
    --instances.subset lite \
    --instances.split test  \
    --instances.shuffle=False \
    --output_dir="trajectories/ethans/$1" \
    --connect_fns True \
    --get_call_paths False \
    --agent.model.name $2 \
    --agent.model.api_base $AZURE_API_BASE \
    --agent.model.api_key $AZURE_API_KEY \
    --skip_id "django,pylint"

cd analysis && bash traj_runner.sh ../trajectories/ethans/$1
cd ..