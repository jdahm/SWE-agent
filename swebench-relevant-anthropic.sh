#!/bin/bash

echo $1

sweagent run-batch \
    --config config/250225_anthropic_relevant.yaml \
    --num_workers 32 \
    --instances.type swe_bench \
    --instances.subset lite \
    --instances.split test  \
    --instances.shuffle=False \
    --output_dir="trajectories/ethans/$1" \
    --relevant_fn_dir="swe_bench_paths/data/labelled_calls_fixed" \
    --get_call_paths False \
    --skip_id "django,pylint"
    # --output_dir="/weka/oe-adapt-default/ethans/swe-agent/call_paths/"

sb-cli submit swe-bench_lite test \
    --predictions_path trajectories/ethans/$1/preds.json \
    --run_id $1

sb-cli submit swe-bench_lite test \
    --predictions_path trajectories/ethans/$1/preds.json \
    --run_id $1

cd analysis && bash traj_runner.sh ../trajectories/ethans/$1
cd ..