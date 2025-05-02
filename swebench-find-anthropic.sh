#!/bin/bash

echo "Directory: $1"
echo "Model Name: $2"
sweagent run-batch \
    --config config/250225_anthropic_call_find.yaml \
    --num_workers 32 \
    --instances.type swe_bench \
    --instances.subset lite \
    --instances.split test  \
    --instances.shuffle=False \
    --output_dir="trajectories/ethans/$1" \
    --find_task True \
    --connect_fns False \
    --get_call_paths False \
    --skip_id "django,pylint" \
    --agent.model.api_key $ANTHROPIC_API_KEY:::$ANTHROPIC_API_KEY1:::$ANTHROPIC_API_KEY2:::$ANTHROPIC_API_KEY3:::$ANTHROPIC_API_KEY4 \
    --agent.model.name $2
    # --output_dir="/weka/oe-adapt-default/ethans/swe-agent/call_paths/"

cd analysis && bash traj_runner.sh ../trajectories/ethans/$1
cd ..