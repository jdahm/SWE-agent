#!/bin/bash
# bash task-find-scripts/task-run-qwen.sh qwen2.5-coder-7b_find_run1 http://jupiter-cs-aus-180.reviz.ai2.in:25781/v1 openai/Qwen2.5-Coder-7B-Instruct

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
    --config config/250225_qwen_call_find.yaml \
    --num_workers 10 \
    --instances.type file \
    --instances.path /weka/oe-adapt-default/ethans/datagen/datagen/data_find/eval_instances.yaml \
    --instances.shuffle=False \
    --output_dir="trajectories/ethans/$RUN_ID" \
    --agent.model.api_base $API_BASE \
    --agent.model.name $MODEL_NAME
