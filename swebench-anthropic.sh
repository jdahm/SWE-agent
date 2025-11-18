#!/bin/bash

echo "Directory: $1"

if [[ -n "$2" ]]; then
    echo "Optional Model Name: $2"
    sweagent run-batch \
        --config config/250225_anthropic_filemap_simple_review.yaml \
        --num_workers 32 \
        --instances.type swe_bench \
        --instances.subset verified \
        --instances.split test  \
        --instances.shuffle=False \
        --output_dir="trajectories/debug/$1" \
        --get_call_paths False \
        --agent.model.api_key ABSKQmVkcm9ja0FQSUtleS12OGM4LWF0LTkxOTY0OTYwNzE2MTpNc1d3WTdpQTlvTUg1RzVXL1pXc3J1SVZOdS9jdkJPQzZLRmxUQWdRZERiVXg2Smk1NFBWN0JJL3o2VT0= \
        --agent.model.name $2
        # --output_dir="/weka/oe-adapt-default/debug/swe-agent/call_paths/"
else
    sweagent run-batch \
        --config config/250225_anthropic_filemap_simple_review.yaml \
        --num_workers 32 \
        --instances.type swe_bench \
        --instances.subset verified \
        --instances.split test  \
        --instances.shuffle=False \
        --output_dir="trajectories/debug/$1" \
        --get_call_paths False \
        --agent.model.api_key $ANTHROPIC_API_KEY:::$ANTHROPIC_API_KEY1:::$ANTHROPIC_API_KEY2:::$ANTHROPIC_API_KEY3:::$ANTHROPIC_API_KEY4
fi

sb-cli submit swe-bench_verified test \
    --predictions_path trajectories/debug/$1/preds.json \
    --run_id $1

sb-cli submit swe-bench_verified test \
    --predictions_path trajectories/debug/$1/preds.json \
    --run_id $1

# cd analysis && bash traj_runner.sh ../trajectories/debug/$1
cd ..