beaker session exec --remote $BEAKER_JOB_ID -- python -m vllm.entrypoints.openai.api_server \
    --model ../llm-weights/Qwen2.5-7B-Instruct \
    --port 12193

cd /