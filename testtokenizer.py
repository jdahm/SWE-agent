import json
from transformers import AutoTokenizer

tokenizer = AutoTokenizer.from_pretrained("Qwen/Qwen3-8B")

# with open("/weka/oe-adapt-default/ethans/datagen/datagen/data/data_expts/test_bug/data/ft_hermes_anthropic_run3_swesmith_think_filtered_qwen3_tokenizer_8_templated.jsonl", "r") as f:
#     chat = [json.loads(line) for line in f.readlines()][0]["messages"]

# print(tokenizer.apply_chat_template(chat, tokenize=False))

# templated = []
# for message in chat:
#     # message["content"] = f"<|im_start|>{message['role']}\n{message['content']}<|im_end|>\n"
# #     print(tokenizer.apply_chat_template([message], tokenize=False))
# #     # templated.append(tokenizer.apply_chat_template([message], tokenize=False))
#     templated.append(message["content"])
# print("".join(templated))

with open("/weka/oe-adapt-default/ethans/SWE-agent/trajectories/debug/32b-search-e2_32b-sb3400-e2_run3/django__django-12708/django__django-12708.traj", "r") as f:
    traj = json.load(f)["history"]
traj_text = ""
for step in traj:
    if isinstance(step["content"], list):
        traj_text += step["content"][0]["text"]
    else:
        traj_text += step["content"]
    if "action" in step:
        traj_text += step["action"]
print(len(tokenizer.encode(traj_text)))