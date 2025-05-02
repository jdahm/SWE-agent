#!/bin/bash

echo "Directory: $1"
echo "Model Name: $2"
sweagent run-batch \
    --config config/250225_gpt_call_find.yaml \
    --num_workers 32 \
    --instances.type swe_bench \
    --instances.subset lite \
    --instances.split test  \
    --instances.shuffle=False \
    --output_dir="trajectories/ethans/$1" \
    --find_task True \
    --connect_fns False \
    --get_call_paths False \
    --agent.model.name $2 \
    --agent.model.api_base $AZURE_API_BASE \
    --agent.model.api_key $AZURE_API_KEY \
    --skip_id "django,pylint"
    # --output_dir="/weka/oe-adapt-default/ethans/swe-agent/call_paths/"

cd analysis && bash traj_runner.sh ../trajectories/ethans/$1
cd ..