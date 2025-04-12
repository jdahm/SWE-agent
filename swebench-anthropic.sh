sweagent run-batch \
    --config config/250225_anthropic_filemap_simple_review.yaml \
    --num_workers 1 \
    --instances.type swe_bench \
    --instances.subset lite \
    --instances.split test  \
    --instances.shuffle=False \
    --output_dir="trajectories/ethans/test_relevant_files_v2" \
    --relevant_fn_dir="swe-bench-paths/data/labelled_calls_fixed" \
    --get_call_paths False
    # --output_dir="/weka/oe-adapt-default/ethans/swe-agent/call_paths/"
