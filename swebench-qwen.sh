#!/bin/bash
# bash swebench-qwen.sh qwen3-8b_test1 http://jupiter-cs-aus-119.reviz.ai2.in:23388/v1 openai/Qwen3-8B

echo "RUN_ID: $1"

# Required argument
RUN_ID=$1
shift

# Optional arguments
API_BASE=${1:-}
MODEL_NAME=${2:-}

echo "  Override API: $API_BASE"
echo "  Override Model: $MODEL_NAME"
sweagent run-batch \
    --config config/250225_qwen_filemap_simple_review.yaml \
    --num_workers 50 \
    --instances.type swe_bench \
    --instances.subset lite \
    --instances.split test \
    --instances.shuffle=False \
    --output_dir="trajectories/ethans/$RUN_ID" \
    --agent.model.api_base $API_BASE \
    --agent.model.name $MODEL_NAME \
    --get_call_paths False \
    --skip_id astropy-7671,astropy-14995
    # --output_dir="/weka/oe-adapt-default/ethans/swe-agent/call_paths/"

sb-cli submit swe-bench_lite test \
    --predictions_path trajectories/ethans/$RUN_ID/preds.json \
    --run_id $RUN_ID

sb-cli submit swe-bench_lite test \
    --predictions_path trajectories/ethans/$RUN_ID/preds.json \
    --run_id $RUN_ID

python swe_bench_analysis/classify_status.py -d trajectories/ethans/$RUN_ID

cd analysis && bash traj_runner.sh ../trajectories/ethans/$RUN_ID
cd ..