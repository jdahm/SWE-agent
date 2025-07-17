#!/bin/bash

echo "Directory: $1"

if [[ -n "$2" ]]; then
    echo "Optional Model Name: $2"
    sweagent run-batch \
        --config config/250225_anthropic_filemap_simple_review.yaml \
        --num_workers 32 \
        --instances.type swe_bench \
        --instances.subset lite \
        --instances.split test  \
        --instances.shuffle=False \
        --output_dir="trajectories/ethans/$1" \
        --get_call_paths False \
        --agent.model.api_key $ANTHROPIC_API_KEY:::$ANTHROPIC_API_KEY1:::$ANTHROPIC_API_KEY2:::$ANTHROPIC_API_KEY3:::$ANTHROPIC_API_KEY4 \
        --agent.model.name $2
        # --output_dir="/weka/oe-adapt-default/ethans/swe-agent/call_paths/"
else
    sweagent run-batch \
        --config config/250225_anthropic_filemap_simple_review.yaml \
        --num_workers 32 \
        --instances.type swe_bench \
        --instances.subset lite \
        --instances.split test  \
        --instances.shuffle=False \
        --output_dir="trajectories/ethans/$1" \
        --get_call_paths False \
        --agent.model.api_key $ANTHROPIC_API_KEY:::$ANTHROPIC_API_KEY1:::$ANTHROPIC_API_KEY2:::$ANTHROPIC_API_KEY3:::$ANTHROPIC_API_KEY4
fi

sb-cli submit swe-bench_lite test \
    --predictions_path trajectories/ethans/$1/preds.json \
    --run_id $1

sb-cli submit swe-bench_lite test \
    --predictions_path trajectories/ethans/$1/preds.json \
    --run_id $1

cd analysis && bash traj_runner.sh ../trajectories/ethans/$1
cd ..