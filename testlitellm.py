import json

from litellm import completion
from litellm import APIError
# from vllm import LLM, SamplingParams

train_file = "/weka/oe-adapt-default/ethans/datagen/datagen/data/data_expts/test_bug/data/ft_hermes_anthropic_run3_swesmith_think_filtered_qwen3_tokenizer_1_toolcall.jsonl"
# USE THIS AS INPUT BECAUSE 
with open(train_file, "r") as f:
    train_instances = [json.loads(line) for line in f.readlines()]
idx = 0
# start_len = len("<|im_start|>assistant\n")
# end_len = len("<|im_end|>\n")
# for message in train_instances[idx]["messages"]:
#     message["content"] = message["content"][start_len:][:-end_len]
for end_input_idx in range(2, len(train_instances[idx]["messages"]), 2):
    print(train_instances[idx]["instance_id"])
    input = train_instances[idx]["messages"]
    expected_response = input[end_input_idx]
    # print(input[:end_input_idx])
    response = completion(
        model="openai/Qwen3-32B-sbv2-dist-e5",  # use the actual name your vLLM model exposes
        messages=input[:end_input_idx],
        api_base="http://ceres-cs-aus-449.reviz.ai2.in:25697/v1",
        api_key="sk-no-key-needed",
        temperature=0.0 # fake key, but required by litellm)
    )
    print("===== EXPECTED =====")
    print(expected_response["content"])
    print("===== ACTUAL =====")
    print(response.choices[0].message.content)
    print("----------")

# try:
#     response = completion(
#         model="openai/Qwen3-8B",  # use the actual name your vLLM model exposes
#         messages=[{"role": "user", "content": "What’s something cool about octopuses?"}],
#         api_base="http://jupiter-cs-aus-152.reviz.ai2.in:24132/v1",
#         api_key="sk-no-key-needed",  # fake key, but required by litellm)
#     )
# except APIError as e:
#     print("caught")
# print(response)

# llm = LLM(
#     model="/weka/oe-adapt-default/ethans/llm-weights/Qwen3-8B-sample8-bsz8-traininput-e255/",
#     trust_remote_code=True,
#     chat_template=None # Key change is here
# )

# sampling_params = SamplingParams(temperature=0.0, max_tokens=2000)

# outputs = llm.generate("".join(input[:end_input_idx]), sampling_params)

# print(outputs)