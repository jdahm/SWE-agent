import time
import re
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
                temperature=0.0
            )
            print(response.choices[0].message.content)
            print("Verified!")
            break
        except Exception as e:
            print(e)
            time.sleep(30)

test_server("openai/GLM-4.5-Air", "http://jupiter-cs-aus-165.reviz.ai2.in:23333/v1")

# with open("testprompt.json", "r") as f:
#     text = f.read()

# pattern = r"'decoded_token':\s*'((?:\\'|[^'])*)'"
# tokens = re.findall(pattern, text)

# print("".join(tokens))