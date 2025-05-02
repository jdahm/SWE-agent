import easyapi

api = easyapi.Api()

print(api.has_model("Qwen/Qwen3-8B"))
print(api.generate("Qwen/Qwen3-8B", "What is 1 + 1?", config={'max_new_tokens': 1024, 'temperature': 0}))