#!/bin/bash

echo "Directory: $1"
echo "Search Model API: $2"
echo "Search Model name: $3"

sweagent run-batch custom \
    --config config/agent_v2.yaml \
    --num_workers 10 \
    --instances.type swe_bench \
    --instances.subset lite \
    --instances.split test  \
    --instances.shuffle=False \
    --output_dir="trajectories/ethans/$1" \
    --get_call_paths False \
    --search_agent.model.api_base $2 \
    --search_agent.model.name $3 \
    --output_dir="/weka/oe-adapt-default/ethans/swe-agent/call_paths/"

export SWEBENCH_API_KEY=swb_4P8I_Z6tg6j9VgyQQFw3Pe82ATwI_hqwt9mWL3_tujg_681676c3

sb-cli submit swe-bench_lite test \
    --predictions_path trajectories/ethans/$1/preds.json \
    --run_id $1

sb-cli submit swe-bench_lite test \
    --predictions_path trajectories/ethans/$1/preds.json \
    --run_id $1

cd analysis && bash traj_runner.sh ../trajectories/ethans/$1
cd ..