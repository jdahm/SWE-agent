import easyapi
import litellm
from openai import OpenAI

api = easyapi.Api()

print(api.has_model("Qwen/Qwen3-8B"))
print(api.generate("Qwen/Qwen3-8B", "What is 1 + 1?", config={'max_new_tokens': 1024, 'temperature': 0}))

client = OpenAI(
    base_url=f"http://ceres-cs-aus-448.reviz.ai2.in:5000/",
    api_key="not-needed"
)

# Make a request
completion = client.chat.completions.create(
    model="Qwen2.5-72B-Instruct",
    messages=[
        {"role": "user", "content": "Hello!"}
    ]
)

print("Response:", completion.choices[0].message.content)