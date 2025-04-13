from openai import OpenAI
client = OpenAI(
    base_url="http://localhost:12193/v1",
)

completion = client.chat.completions.create(
  model="llm-weights/Qwen2.5-7B-Instruct",
  messages=[
    {"role": "user", "content": "Hello!"}
  ]
)

print(completion.choices[0].message)