sweagent run-batch \
    --config config/default.yaml \
    --agent.model.name gpt-4o \
    --num_workers 1 \
    --instances.type swe_bench \
    --instances.subset lite \
    --instances.split test  \
    --instances.shuffle=False \
    --output_dir="swe-bench-paths/data/labelled_calls_fixed" \
    --get_call_paths True \
    --skip_id "pylint,django"
    # --output_dir="/weka/oe-adapt-default/ethans/swe-agent/call_paths/"