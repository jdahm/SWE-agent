import json

from litellm import completion
from litellm import APIError
# from vllm import LLM, SamplingParams

train_file = "/weka/oe-adapt-default/ethans/tmp/scaling/repo_2122_xml_notrain.jsonl"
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
        model="openai/Mistral-Small-3.1-24B-Instruct-2503-repo-2122",  # use the actual name your vLLM model exposes
        messages=input[:end_input_idx],
        api_base="http://jupiter-cs-aus-186.reviz.ai2.in:28920/v1",
        api_key="sk-no-key-needed",
        logprobs=True,
        temperature=0.0 # fake key, but required by litellm)
    )
    print("===== EXPECTED =====")
    # print(expected_response["content"])
    print("===== ACTUAL =====")
    print(response.choices[0])
    print("----------")
    break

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