#!/bin/bash

if [[ -n "$$4" ]]; then
    mode=$4
else
    mode=verified
fi

echo "Directory: $1"
echo "Edit Model API: $2"
echo "Edit Model name: $3"
echo "Mode: $mode"
sweagent run-batch custom \
    --config config/agent_v2_qwen.yaml \
    --num_workers 64 \
    --instances.type swe_bench \
    --instances.subset $mode \
    --instances.split test  \
    --instances.shuffle=False \
    --output_dir="trajectories/debug/$1" \
    --get_call_paths False \
    --search_agent.model.per_instance_call_limit 15 \
    --search_agent.model.per_instance_cost_limit 3.0 \
    --search_agent.model.total_cost_limit 1000.0 \
    --edit_agent.model.api_base $2 \
    --edit_agent.model.name $3 \
    --edit_agent.model.per_instance_cost_limit 0.0 \
    --edit_agent.model.per_instance_call_limit 100 \
    --edit_agent.model.total_cost_limit 0.0

# export SWEBENCH_API_KEY=swb_fWEhmEBU5FDbPH6z7CqFWDxPXW9DlewymPjSYx9L5-s_67fcaf65

echo "sb-cli submit swe-bench_$mode test --predictions_path trajectories/debug/$1/preds.json --run_id $1"

sb-cli submit swe-bench_$mode test \
    --predictions_path trajectories/debug/$1/preds.json \
    --run_id $1

sb-cli submit swe-bench_$mode test \
    --predictions_path trajectories/debug/$1/preds.json \
    --run_id $1
