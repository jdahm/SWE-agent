import subprocess
import time
from openai import OpenAI, APIConnectionError

def start_server(model_path, port):
    # Start vLLM server as a subprocess
    server_process = subprocess.Popen([
        "python", "-m", "vllm.entrypoints.openai.api_server",
        "--model", "/".join(model_path.split("/")[1:]),
        "--port", str(port)
    ])
    return server_process

def close_server(server_process):
    # Terminate a running vLLM server
    server_process.terminate()
    return server_process.wait()