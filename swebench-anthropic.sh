sweagent run-batch \
    --config config/250225_anthropic_call_path.yaml\
    --num_workers 1 \
    --instances.type swe_bench \
    --instances.subset lite \
    --instances.split test  \
    --instances.shuffle=False \
    --output_dir="swe-bench-paths/data/anthropic_call_paths" \
    --get_call_paths False \
    --skip_id "pylint,django"
    # --output_dir="/weka/oe-adapt-default/ethans/swe-agent/call_paths/"