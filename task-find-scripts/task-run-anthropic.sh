#!/bin/bash

echo "Directory: $1"
sweagent run-batch \
    --config config/250225_anthropic_call_find.yaml \
    --num_workers 32 \
    --instances.type file \
    --instances.path /weka/oe-adapt-default/ethans/datagen/datagen/data_find/post_instances_swebench-90pr.yaml \
    --instances.shuffle=False \
    --output_dir="../datagen/datagen/synthetic/find/distill/$1" \
    --agent.model.api_key $ANTHROPIC_API_KEY:::$ANTHROPIC_API_KEY1:::$ANTHROPIC_API_KEY2:::$ANTHROPIC_API_KEY3:::$ANTHROPIC_API_KEY4
