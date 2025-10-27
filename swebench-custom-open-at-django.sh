#!/bin/bash

if [[ -n "$6" ]]; then
    mode=$6
else
    mode=verified
fi

echo "RUNNING: swebench-custom-open-at"
echo "Directory: $1"
echo "Search Model API: $2"
echo "Search Model name: $3"
echo "Edit Model API: $4"
echo "Edit Model name: $5"

sweagent run-batch custom \
    --config config/agent_v2_qwen_alltools.yaml \
    --num_workers 32 \
    --instances.type swe_bench \
    --instances.subset $mode \
    --instances.split test  \
    --instances.shuffle=False \
    --output_dir="trajectories/debug/$1" \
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
    --edit_agent.model.total_cost_limit 0.0 \
    --search_patch True \
    --process_search_mode new \
    --keep_id django
    # --skip_id astropy__astropy-14096,django__django-16661,sympy__sympy-15349

export SWEBENCH_API_KEY=swb_qrniLfyD5CXn1aEyOTrserLmNaL6IoRfc9gF6c-4ycI_68f46e19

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
