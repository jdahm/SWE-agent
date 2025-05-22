#!/bin/bash

echo "Directory: $1"
echo "Search Model API: $2"
echo "Search Model name: $3"

sweagent run-batch custom \
    --config config/agent_v2.yaml \
    --num_workers 128 \
    --instances.type swe_bench \
    --instances.subset lite \
    --instances.split test  \
    --instances.shuffle=False \
    --output_dir="trajectories/ethans/$1" \
    --get_call_paths False \
    --search_agent.model.api_base $2 \
    --search_agent.model.name $3

# export SWEBENCH_API_KEY=swb_fWEhmEBU5FDbPH6z7CqFWDxPXW9DlewymPjSYx9L5-s_67fcaf65

sb-cli submit swe-bench_lite test \
    --predictions_path trajectories/ethans/$1/preds.json \
    --run_id $1

sb-cli submit swe-bench_lite test \
    --predictions_path trajectories/ethans/$1/preds.json \
    --run_id $1

cd analysis && bash traj_runner.sh ../trajectories/ethans/$1
cd ..