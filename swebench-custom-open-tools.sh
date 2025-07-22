#!/bin/bash
# optional sixth parameter for swebench verified or lite
if [[ -n "$6" ]]; then
    mode=$6
else
    mode=verified
fi

echo "Directory: $1"
echo "Search Model API: $2"
echo "Search Model name: $3"
echo "Edit Model API: $4"
echo "Edit Model name: $5"
echo "SWE Bench Mode: $mode"

sweagent run-batch custom \
    --config config/agent_v4.yaml \
    --num_workers 32 \
    --instances.type swe_bench \
    --instances.subset $mode \
    --instances.split test  \
    --instances.shuffle=False \
    --output_dir="trajectories/ethans/$1" \
    --get_call_paths False \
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

echo "sb-cli submit swe-bench_$mode test --predictions_path trajectories/ethans/$1/preds.json --run_id $1"

sb-cli submit swe-bench_$mode test --predictions_path trajectories/ethans/$1/preds.json --run_id $1

sb-cli submit swe-bench_$mode test --predictions_path trajectories/ethans/$1/preds.json --run_id $1

python swe_bench_analysis/classify_status.py -d trajectories/ethans/$1

cd analysis && bash traj_runner.sh ../trajectories/ethans/$1
cd ..
