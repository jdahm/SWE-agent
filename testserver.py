import subprocess
import time
from openai import OpenAI

# Path to your model folder
model_path = "../llm-weights/Qwen2.5-7B-Instruct"
port = 12193

# Start vLLM server as a subprocess
server_process = subprocess.Popen([
    "python", "-m", "vllm.entrypoints.openai.api_server",
    "--model", model_path,
    "--port", str(port)
])

# Wait a few seconds to ensure server is ready
# time.sleep(120)
while True:
    try:
        # Create OpenAI-compatible client
        client = OpenAI(
            base_url=f"http://localhost:{port}/v1",
            api_key="not-needed"
        )

        # Make a request
        completion = client.chat.completions.create(
            model=model_path,
            messages=[
                {"role": "user", "content": "Hello!"}
            ]
        )

        print("Response:", completion.choices[0].message.content)
        break
    except ConnectionError:
        print("Sleeping for 20 seconds...")
        time.sleep(20)

# Cleanly shut down the vLLM server when done
server_process.terminate()
server_process.wait()
