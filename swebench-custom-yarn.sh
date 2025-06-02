#!/bin/bash

echo "Directory: $1"
echo "Search Model API: $2"
echo "Search Model name: $3"
echo "Edit Model API: $4"
echo "Edit Model name: $5"

sweagent run-batch custom \
    --config config/agent_v2_qwen.yaml \
    --num_workers 32 \
    --instances.type swe_bench \
    --instances.subset lite \
    --instances.split test  \
    --instances.shuffle=False \
    --output_dir="trajectories/ethans/$1" \
    --get_call_paths False \
    --search_agent.model.api_base $2 \
    --search_agent.model.per_instance_call_limit 40 \
    --search_agent.model.per_instance_cost_limit 0.0 \
    --search_agent.model.total_cost_limit 0.0 \
    --search_agent.model.name $3 \
    --edit_agent.model.api_base $4 \
    --edit_agent.model.name $5 \
    --edit_agent.model.per_instance_cost_limit 0.0 \
    --edit_agent.model.per_instance_call_limit 60 \
    --edit_agent.model.total_cost_limit 0.0 \
    --skip_id django__django-12284,py-14995,go-11999,go-11848,go-13158,rn-13142,rn-15512,x-11445,x-8801,py-14024,py-15609,py-20639,py-19487,py-24909,go-23299,ib-23299

# export SWEBENCH_API_KEY=swb_fWEhmEBU5FDbPH6z7CqFWDxPXW9DlewymPjSYx9L5-s_67fcaf65

sb-cli submit swe-bench_lite test \
    --predictions_path trajectories/ethans/$1/preds.json \
    --run_id $1

sb-cli submit swe-bench_lite test \
    --predictions_path trajectories/ethans/$1/preds.json \
    --run_id $1

cd analysis && bash traj_runner.sh ../trajectories/ethans/$1
cd ..