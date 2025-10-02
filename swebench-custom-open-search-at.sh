#!/bin/bash

# if [[ -n "$$4" ]]; then
#     mode=$4
# else
#     mode=verified
# fi
mode=verified

echo "Directory: $1"
echo "Search Model API: $2"
echo "Search Model name: $3"
echo "Mode: $mode"
sweagent run-batch custom \
    --config config/agent_v2_qwen_alltools.yaml \
    --num_workers 32 \
    --instances.type swe_bench \
    --instances.subset $mode \
    --instances.split test  \
    --instances.shuffle=False \
    --output_dir="trajectories/debug/$1" \
    --get_call_paths False \
    --search_agent.model.per_instance_call_limit 15 \
    --search_agent.model.per_instance_cost_limit 0.0 \
    --search_agent.model.total_cost_limit 0.0 \
    --search_agent.model.api_base $2 \
    --search_agent.model.name $3 \
    --edit_agent.model.per_instance_cost_limit 5.0 \
    --edit_agent.model.per_instance_call_limit 55 \
    --edit_agent.model.total_cost_limit 1000.0

# python /weka/oe-adapt-default/ethans/datagen/datagen/data/create_pred.py -d trajectories/debug/$1

export SWEBENCH_API_KEY=swb_WmaEXaTGhWr03aYqWzIg34AGP1s_xMXXVDorHe0XBJQ_68db0bea

python /weka/oe-adapt-default/ethans/SWE-agent/swe_bench_analysis/examine_tools.py -d trajectories/debug/$1

echo "sb-cli submit swe-bench_$mode test --predictions_path trajectories/debug/$1/preds.json --run_id $1"

sb-cli submit swe-bench_$mode test \
    --predictions_path trajectories/debug/$1/preds.json \
    --run_id $1

sb-cli submit swe-bench_$mode test \
    --predictions_path trajectories/debug/$1/preds.json \
    --run_id $1

sb-cli submit swe-bench_$mode test \
    --predictions_path trajectories/debug/$1/preds.json \
    --run_id $1