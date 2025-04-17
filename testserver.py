import subprocess
import time
from openai import OpenAI, APIConnectionError

# # Path to your model folder
# model_path = "../llm-weights/Qwen2.5-7B-Instruct"
# port = 12193

# # Start vLLM server as a subprocess
# server_process = subprocess.Popen([
#     "python", "-m", "vllm.entrypoints.openai.api_server",
#     "--model", model_path,
#     "--port", str(port)
# ])

# Wait a few seconds to ensure server is ready
# time.sleep(120)
retries = 10
while True:
    try:
        # Create OpenAI-compatible client
        client = OpenAI(
            base_url=f"http://jupiter-cs-aus-139.reviz.ai2.in:8000/v1",
            api_key="not-needed"
        )

        # Make a request
        completion = client.chat.completions.create(
            model="Qwen2.5-Coder-32B-Instruct",
            messages=[
                {"role": "user", "content": "Hello!"}
            ]
        )

        print("Response:", completion.choices[0].message.content)
        break
    except APIConnectionError as e:
        if retries == 0:
            raise(e)
        print("Sleeping for 20 seconds...")
        time.sleep(20)
        retries -= 1
        print(f"Retries left: {retries}")
#     except Exception as e:
#         server_process.terminate()
#         server_process.wait() 

# # Cleanly shut down the vLLM server when done
# server_process.terminate()
# server_process.wait()
