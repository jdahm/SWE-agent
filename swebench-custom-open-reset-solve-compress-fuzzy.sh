#!/bin/bash

echo "Directory: $1"
echo "Search Model API: $2"
echo "Search Model name: $3"
echo "Edit Model API: $4"
echo "Edit Model name: $5"

sweagent run-batch custom \
    --config config/agent_v6.yaml \
    --num_workers 50 \
    --instances.type swe_bench \
    --instances.subset lite \
    --instances.split test  \
    --instances.shuffle=False \
    --output_dir="trajectories/ethans/$1" \
    --get_call_paths False \
    --search_agent.model.api_base $2 \
    --reset_search_agent.model.api_base $2 \
    --search_agent.model.per_instance_call_limit 15 \
    --search_agent.model.per_instance_cost_limit 0.0 \
    --search_agent.model.total_cost_limit 0.0 \
    --search_agent.model.name $3 \
    --reset_search_agent.model.per_instance_call_limit 15 \
    --reset_search_agent.model.per_instance_cost_limit 0.0 \
    --reset_search_agent.model.total_cost_limit 0.0 \
    --reset_search_agent.model.name $3 \
    --edit_agent.model.api_base $4 \
    --edit_agent.model.name $5 \
    --edit_agent.model.per_instance_cost_limit 0.0 \
    --edit_agent.model.per_instance_call_limit 100 \
    --edit_agent.model.total_cost_limit 0.0 \
    --reset_edit_agent.model.api_base $4 \
    --reset_edit_agent.model.name $5 \
    --reset_edit_agent.model.per_instance_cost_limit 0.0 \
    --reset_edit_agent.model.per_instance_call_limit 100 \
    --reset_edit_agent.model.total_cost_limit 0.0

# export SWEBENCH_API_KEY=swb_fWEhmEBU5FDbPH6z7CqFWDxPXW9DlewymPjSYx9L5-s_67fcaf65

sb-cli submit swe-bench_lite test --predictions_path trajectories/ethans/$1/preds.json --run_id $1

sb-cli submit swe-bench_lite test \
    --predictions_path trajectories/ethans/$1/preds.json \
    --run_id $1

python swe_bench_analysis/classify_status.py -d trajectories/ethans/$1

cd analysis && bash traj_runner.sh ../trajectories/ethans/$1
cd ..