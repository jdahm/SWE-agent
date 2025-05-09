#!/bin/bash

echo "Directory: $1"
sweagent run-batch \
    --config config/250225_anthropic_call_find.yaml \
    --num_workers 32 \
    --instances.type find \
    --instances.path ../datagen/instances.yaml  \
    --instances.shuffle=False \
    --output_dir="../datagen/synthetic/find/$1" \
    --find_task True \
    --agent.model.api_key $ANTHROPIC_API_KEY:::$ANTHROPIC_API_KEY1:::$ANTHROPIC_API_KEY2:::$ANTHROPIC_API_KEY3:::$ANTHROPIC_API_KEY4

cd analysis && bash traj_runner.sh ../datagen/synthetic/find/$1
cd ..