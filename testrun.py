from litellm import completion

def test_server(model_name, api_base):
    while True:
        try:
            print(f"Test query: {api_base} {model_name}")
            response = completion(
                model=model_name,  # use the actual name your vLLM model exposes
                messages=[{"role": "user", "content": "What’s something cool about corgis?"}, ],
                api_base=api_base,
                api_key="sk-no-key-needed",  # fake key, but required by litellm)
            )
            print("Verified!")
            break
        except APIError as e:
            time.sleep(30)

test_server("openai/Qwen3-32B-sbv2-dist-e5", "http://jupiter-cs-aus-147.reviz.ai2.in:27720/v1")