#!/bin/bash

echo "Directory: $1"
echo "Search Model API: $2"
echo "Search Model name: $3"
echo "Edit Model API: $4"
echo "Edit Model name: $5"

sweagent run-batch custom \
    --config config/agent_v4_rp.yaml \
    --num_workers 64 \
    --instances.type swe_bench \
    --instances.subset lite \
    --instances.split test  \
    --instances.shuffle=False \
    --output_dir="trajectories/debug/$1" \
    --reprod_module True \
    --search_agent.model.api_base $2 \
    --search_agent.model.per_instance_call_limit 15 \
    --search_agent.model.per_instance_cost_limit 0.0 \
    --search_agent.model.total_cost_limit 0.0 \
    --search_agent.model.name $3 \
    --edit_agent.model.api_base $4 \
    --edit_agent.model.name $5 \
    --edit_agent.model.per_instance_cost_limit 0.0 \
    --edit_agent.model.per_instance_call_limit 100 \
    --edit_agent.model.total_cost_limit 0.0

# export SWEBENCH_API_KEY=swb_fWEhmEBU5FDbPH6z7CqFWDxPXW9DlewymPjSYx9L5-s_67fcaf65
export SWEBENCH_API_KEY=swb_95vzjfakGlC8-tTXjQT0DLtRAVIAngxwbu4Z9GMgqkg_68897b8e

echo "sb-cli submit swe-bench_lite test --predictions_path trajectories/debug/$1/preds.json --run_id $1"

sb-cli submit swe-bench_lite test \
    --predictions_path trajectories/debug/$1/preds.json \
    --run_id $1

sb-cli submit swe-bench_lite test \
    --predictions_path trajectories/debug/$1/preds.json \
    --run_id $1

