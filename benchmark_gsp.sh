echo "500"
python -m sglang.bench_serving \
        --backend sglang-oai-chat \
        --base-url $1 \
        --model $2 \
        --gsp-num-groups 128 \
        --gsp-prompts-per-group 2 \
        --gsp-system-prompt-len 1000 \
        --gsp-question-len 500 \
        --gsp-output-len 1000 \
        --num-prompts 1024 \
        --flush-cache \
        --disable-stream \
        --dataset-name generated-shared-prefix


# echo "25000"
# python -m sglang.bench_serving \
#         --backend sglang-oai \
#         --base-url $1 \
#         --model $2 \
#         --gsp-num-groups 128 \
#         --gsp-prompts-per-group 2 \
#         --gsp-system-prompt-len 1000 \
#         --gsp-question-len 25000 \
#         --gsp-output-len 1000 \
#         --num-prompts 1024 \
#         --flush-cache \
#         --dataset-name generated-shared-prefix

# echo "12500"
# python -m sglang.bench_serving \
#         --backend sglang-oai \
#         --base-url $1 \
#         --model $2 \
#         --gsp-num-groups 128 \
#         --gsp-prompts-per-group 2 \
#         --gsp-system-prompt-len 1000 \
#         --gsp-question-len 12500 \
#         --gsp-output-len 1000 \
#         --num-prompts 1024 \
#         --flush-cache \
#         --dataset-name generated-shared-prefix


# echo "6000"
# python -m sglang.bench_serving \
#         --backend sglang-oai \
#         --base-url $1 \
#         --model $2 \
#         --gsp-num-groups 128 \
#         --gsp-prompts-per-group 2 \
#         --gsp-system-prompt-len 1000 \
#         --gsp-question-len 6000 \
#         --gsp-output-len 1000 \
#         --num-prompts 1024 \
#         --flush-cache \
#         --dataset-name generated-shared-prefix


# echo "3000"
# python -m sglang.bench_serving \
#         --backend sglang-oai \
#         --base-url $1 \
#         --model $2 \
#         --gsp-num-groups 128 \
#         --gsp-prompts-per-group 2 \
#         --gsp-system-prompt-len 1000 \
#         --gsp-question-len 3000 \
#         --gsp-output-len 1000 \
#         --num-prompts 1024 \
#         --flush-cache \
#         --dataset-name generated-shared-prefix


# echo "1500"
# python -m sglang.bench_serving \
#         --backend sglang-oai \
#         --base-url $1 \
#         --model $2 \
#         --gsp-num-groups 128 \
#         --gsp-prompts-per-group 2 \
#         --gsp-system-prompt-len 1000 \
#         --gsp-question-len 1500 \
#         --gsp-output-len 1000 \
#         --num-prompts 1024 \
#         --flush-cache \
#         --dataset-name generated-shared-prefix
