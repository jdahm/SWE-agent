#!/bin/bash
# bash swebench-qwen.sh qwen3-8b_test1 http://jupiter-cs-aus-119.reviz.ai2.in:23388/v1 openai/Qwen3-8B

if [[ -n "$4" ]]; then
    mode=$4
else
    mode=lite
fi

echo "RUN_ID: $1"
echo "Mode: $mode"

# Required argument
RUN_ID=$1
shift

# Optional arguments
API_BASE=${1:-}
MODEL_NAME=${2:-}

echo "  Override API: $API_BASE"
echo "  Override Model: $MODEL_NAME"
sweagent run-batch \
    --config config/250225_mistral_filemap_simple_review.yaml \
    --num_workers 64 \
    --instances.type swe_bench \
    --instances.subset $mode \
    --instances.split test \
    --instances.shuffle=False \
    --output_dir="trajectories/debug/$RUN_ID" \
    --agent.model.api_base $API_BASE \
    --agent.model.name $MODEL_NAME \
    --get_call_paths False
    # --output_dir="/weka/oe-adapt-default/ethans/swe-agent/call_paths/"

# python /weka/oe-adapt-default/ethans/datagen/datagen/data/create_pred.py -d trajectories/debug/$RUN_ID

export SWEBENCH_API_KEY=swb_oqtUIpKc9k9IxVjLwe8v_PBN0kzrqLky6fX1JzgzcZg_68e2f947


python /weka/oe-adapt-default/ethans/SWE-agent/swe_bench_analysis/examine_tools.py -d trajectories/debug/$RUN_ID

echo "sb-cli submit swe-bench_$mode test --predictions_path trajectories/debug/$RUN_ID/preds.json --run_id $RUN_ID"

sb-cli submit swe-bench_$mode test \
    --predictions_path trajectories/debug/$RUN_ID/preds.json \
    --run_id $RUN_ID

sb-cli submit swe-bench_$mode test \
    --predictions_path trajectories/debug/$RUN_ID/preds.json \
    --run_id $RUN_ID