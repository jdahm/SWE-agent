from openai import OpenAI
client = OpenAI(
    base_url="http://localhost:12193/v1",
    api_key="token-abc123",
)

completion = client.chat.completions.create(
  model="llm-weights/Meta-Llama-3-8B-Instruct",
  messages=[
    {"role": "user", "content": "Hello!"}
  ]
)

print(completion.choices[0].message)