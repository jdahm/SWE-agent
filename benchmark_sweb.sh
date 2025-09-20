echo "Directory: $1"
echo "Model API: $2"
echo "Model name: $3"

sweagent run-batch \
    --config config/250225_qwen_filemap_simple_review.yaml \
    --num_workers 64 \
    --instances.type swe_bench \
    --instances.subset verified \
    --instances.split test \
    --instances.shuffle=False \
    --output_dir="trajectories/benchmark/$1" \
    --agent.model.api_base $2 \
    --agent.model.name $3