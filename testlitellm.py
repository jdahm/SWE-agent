from litellm import completion
from litellm import APIError

response = completion(
    model="openai/Devstral-Small-2505",  # use the actual name your vLLM model exposes
    messages=[{"role": "user", "content": "What’s something cool about octopuses?"}],
    api_base="http://ceres-cs-aus-442.reviz.ai2.in:24913/v1",
    api_key="sk-no-key-needed",  # fake key, but required by litellm)
)
print(response)

# try:
#     response = completion(
#         model="openai/Qwen3-8B",  # use the actual name your vLLM model exposes
#         messages=[{"role": "user", "content": "What’s something cool about octopuses?"}],
#         api_base="http://jupiter-cs-aus-152.reviz.ai2.in:24132/v1",
#         api_key="sk-no-key-needed",  # fake key, but required by litellm)
#     )
# except APIError as e:
#     print("caught")
print(response)