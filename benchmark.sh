echo "Do not include /v1 on url"
python -m sglang.bench_serving \
        --backend sglang-oai \
        --dataset-path ShareGPT_V3_unfiltered_cleaned_split.json \
        --base-url $1 \
        --num-prompts 1000 \
        --random-input-len 25000 \
        --random-output-len 1000 \
        --model $2