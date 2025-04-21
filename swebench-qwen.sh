#!/bin/bash

echo "RUN_ID: $1"

# Required argument
RUN_ID=$1
shift

# Optional arguments
API_BASE=${1:-}
MODEL_NAME=${2:-}

if [[ -n "$API_BASE" && -n "$MODEL_NAME" ]]; then
    echo "  Override API: $API_BASE"
    echo "  Override Model: $MODEL_NAME"
    sweagent run-batch \
        --config config/250225_qwen_filemap_simple_review.yaml \
        --num_workers 1 \
        --instances.type swe_bench \
        --instances.subset lite \
        --instances.split test \
        --instances.shuffle=False \
        --output_dir="trajectories/ethans/$RUN_ID" \
        --agent.model.api_base $API_BASE \
        --agent.model.name $MODEL_NAME \
        --get_call_paths False \
        --skip_id django,pylint,astropy,matplotlib__matplotlib-23476,matplotlib__matplotlib-23913
        # --output_dir="/weka/oe-adapt-default/ethans/swe-agent/call_paths/"
elif [[ -n "$API_BASE" || -n "$MODEL_NAME" ]]; then
    if [[ -n "$API_BASE" ]]; then
        echo "  Override API: $API_BASE"
        sweagent run-batch \
            --config config/250225_qwen_filemap_simple_review.yaml \
            --num_workers 32 \
            --instances.type swe_bench \
            --instances.subset lite \
            --instances.split test \
            --instances.shuffle=False \
            --output_dir="trajectories/ethans/$RUN_ID" \
            --agent.model.api_base $API_BASE \
            --get_call_paths False
    fi
    if [[ -n "$MODEL_NAME" ]]; then
        echo "  Override Model: $MODEL_NAME"
        sweagent run-batch \
            --config config/250225_qwen_filemap_simple_review.yaml \
            --num_workers 32 \
            --instances.type swe_bench \
            --instances.subset lite \
            --instances.split test \
            --instances.shuffle=False \
            --output_dir="trajectories/ethans/$RUN_ID" \
            --agent.model.name $MODEL_NAME \
            --get_call_paths False
    fi
else
    echo "Using defaults"
    sweagent run-batch \
        --config config/250225_qwen_filemap_simple_review.yaml \
        --num_workers 32 \
        --instances.type swe_bench \
        --instances.subset lite \
        --instances.split test \
        --instances.shuffle=False \
        --output_dir="trajectories/ethans/$RUN_ID" \
        --get_call_paths False
        # --output_dir="/weka/oe-adapt-default/ethans/swe-agent/call_paths/"
fi

sb-cli submit swe-bench_lite test \
    --predictions_path trajectories/ethans/$RUN_ID/preds.json \
    --run_id $RUN_ID

sb-cli submit swe-bench_lite test \
    --predictions_path trajectories/ethans/$RUN_ID/preds.json \
    --run_id $RUN_ID

cd analysis && bash traj_runner.sh ../trajectories/ethans/$RUN_ID
cd ..