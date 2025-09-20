echo "Do not include /v1 on url"
python -m sglang.bench_serving \
        --backend sglang-oai \
        --base-url $1 \
        --num-prompts 1000 \
        --random-input-len 25000 \
        --random-output-len 1000 \
        --model $2