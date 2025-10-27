import argparse
import copy
import json
import re
import subprocess
import time

from litellm import completion, APIError

def get_args():
    parser = argparse.ArgumentParser()
    parser.add_argument('-c','--config', help='')
    return parser.parse_args()

def test_server(model_name, api_base):
    while True:
        try:
            print(f"Test query: {api_base} {model_name}")
            response = completion(
                model=model_name,  # use the actual name your vLLM model exposes
                messages=[{"role": "user", "content": "What’s something cool about corgis?"}],
                api_base=api_base,
                api_key="sk-no-key-needed",  # fake key, but required by litellm)
            )
            print("Verified!")
            break
        except Exception as e:
            print(e)
            time.sleep(30)

def parse_experiment_id(text):
    print(text)
    match = re.search(r'Experiment\s+(\w+)\s+submitted', text)
    return match.group(1)

def create_experiment(expt_config):
    command = ["bash", 
                "vllm_server.sh", 
                expt_config["name"], 
                str(expt_config["port"]), 
                expt_config["sample"],
                str(expt_config["gpu_count"]),
                str(expt_config["seed"])]
    print(" ".join(command))
    output = subprocess.run(command, capture_output=True).stdout.decode('utf-8')
    return parse_experiment_id(output)

def check_is_running(experiment_id):
    output = subprocess.run(["beaker", "experiment", "get", experiment_id, "--format", "json"], capture_output=True).stdout.decode('utf-8')
    json_output = json.loads(output)
    return "ready" in json_output[0]["jobs"][-1]["status"]

def get_hostname(experiment_id):
    output = subprocess.run(["beaker", "experiment", "get", experiment_id, "--format", "json"], capture_output=True).stdout.decode('utf-8')
    json_output = json.loads(output)
    for var in json_output[0]["jobs"][-1]["execution"]["spec"]["envVars"]:
        if var["name"] == "BEAKER_NODE_HOSTNAME":
            return var["value"]

def get_command(module_name, config, ids):
    return [f"http://{ids[module_name]['hostname']}:{config[module_name]['port']}/v1", f"openai/{config[module_name]['name']}"]

def split_extra_commands(extra_commands):
    if extra_commands.strip() == "":
        return None
    else:
        return extra_commands.split("::")

def main():
    args = get_args()
    with open(args.config, "r") as f:
        config = json.load(f)
    if not config["metadata"].get("all", False):
        ids = {}
        print("Creating experiments...")
        for module_name, expt_config in config.items():
            if module_name != "metadata":
                ids[module_name] = {"id": create_experiment(expt_config), "ready": False}
        print("Waiting for servers...")
        while not all([item["ready"] for item in ids.values()]):
            print("\tSleeping for 30s...")
            time.sleep(30)
            for module_name in ids:
                if not ids[module_name]["ready"]:
                    if check_is_running(ids[module_name]["id"]):
                        print(module_name, "is ready...")
                        ids[module_name]["ready"] = True
                        ids[module_name]["hostname"] = get_hostname(ids[module_name]["id"])
        command = f"bash {config['metadata']['script_name']} {config['metadata']['expt_name']}"
        for module_name in ids:
            command += " " + " ".join(get_command(module_name, config, ids))
        if config['metadata']['extra_commands']:
            command += " " + " ".join(split_extra_commands(config['metadata']['extra_commands']))
        print(f"{config['metadata']['expt_name']}.sh:", command)

        # Verify things are up and running
        time.sleep(120) # Wait for servers to be setup
        print("Running test queries...")
        for module_name in ids:
            print(module_name + ":")
            test_server(get_command(module_name, config, ids)[1], get_command(module_name, config, ids)[0])
        with open(f"submit_cmds/{config['metadata']['expt_name']}.sh", "w") as f:
            f.write(command)
    else:
        config['metadata']['expt_name'] = f"{config['search_agent']['name'][6:].lower()}_{config['edit_agent']['name'][6:].lower()}"
        edit_agent_config = config.pop("edit_agent")
        ids = {}
        for i, seed in enumerate([42, 31, 27]):
            cur_config = copy.deepcopy(edit_agent_config)
            cur_config["port"] = edit_agent_config["port"] + i
            cur_config["seed"] = seed
            config[f"edit_agent_{i+1}"] = cur_config
        print("Creating experiments...")
        for module_name, expt_config in config.items():
            if module_name != "metadata":
                ids[module_name] = {"id": create_experiment(expt_config), "ready": False}
        print("Waiting for servers...")
        while not all([item["ready"] for item in ids.values()]):
            print("\tSleeping for 30s...")
            time.sleep(30)
            for module_name in ids:
                if not ids[module_name]["ready"]:
                    if check_is_running(ids[module_name]["id"]):
                        print(module_name, "is ready...")
                        ids[module_name]["ready"] = True
                        ids[module_name]["hostname"] = get_hostname(ids[module_name]["id"])
        search_commands = get_command("search_agent", config, ids)
        test_server(search_commands[1], search_commands[0])
        search_command = " ".join(search_commands)
        ids.pop("search_agent")
        print("===== COMMANDS =====")
        for module_name in ids:
            command = f"bash {config['metadata']['script_name']} {config['metadata']['expt_name']}_run{module_name[-1]}"
            command += " " + search_command + " " + " ".join(get_command(module_name, config, ids))
            print("-----")
            print(command)
        print("===== VERIFICATION =====")
        for module_name in ids:
            print(module_name + ":")
            test_server(get_command(module_name, config, ids)[1], get_command(module_name, config, ids)[0])

if __name__ == "__main__":
    main()