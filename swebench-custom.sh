#!/bin/bash
if [[ -n "$6" ]]; then
    mode=$6
else
    mode=lite
fi

echo "Directory: $1"
echo "Search Model API: $2"
echo "Search Model name: $3"
echo "Edit Model API: $4"
echo "Edit Model name: $5"

sweagent run-batch custom \
    --config config/agent_v2_qwen.yaml \
    --num_workers 64 \
    --instances.type swe_bench \
    --instances.subset $mode \
    --instances.split test  \
    --instances.shuffle=False \
    --output_dir="trajectories/ethans/$1" \
    --get_call_paths False \
    --search_agent.model.per_instance_call_limit 15 \
    --edit_agent.model.per_instance_call_limit 100

echo "sb-cli submit swe-bench_$mode test --predictions_path trajectories/ethans/$1/preds.json --run_id $1"

sb-cli submit swe-bench_$mode test --predictions_path trajectories/ethans/$1/preds.json --run_id $1

sb-cli submit swe-bench_$mode test --predictions_path trajectories/ethans/$1/preds.json --run_id $1