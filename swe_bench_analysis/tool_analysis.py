import argparse
import json
import re
import os
from typing import Dict, Any, List
from tqdm import tqdm

def get_args():
    parser = argparse.ArgumentParser()
    parser.add_argument('-d','--directory', help='directory of generated trajectories using model')
    return parser.parse_args()

def target_found():
    pass

format_fail_msg = "Exit due to repeated format/blocklist/bash syntax errors"
context_fail_msg = "Exit due to context window"
def main():
    args = get_args()
    results = {"use_tools": 0, 
                "fail_after_tools": {"context": 0, "format": 0}, "total": 0}
    fail_ids = []
    subfolders = sorted(os.listdir(args.directory))
    for instance_id in tqdm(subfolders):
        last_tool_use = -1
        traj_path = os.path.join(args.directory, instance_id, f"{instance_id}.traj")
        if not os.path.isfile(traj_path):
            continue
        with open(traj_path, "r") as f:
            traj_dict = json.load(f)
        for i, step in enumerate(traj_dict["history"]):
            if "<analysis>" in step["content"]:
                last_tool_use = i
            elif isinstance(step["content"], list) and "<analysis>" in step["content"][0]["text"]:
                last_tool_use = i
            elif step["content"] == format_fail_msg and i - 2 == last_tool_use:
                results["fail_after_tools"]["format"] += 1
                fail_ids.append(instance_id)
                break
            elif step["content"] == context_fail_msg and i - 2 == last_tool_use:
                results["fail_after_tools"]["context"] += 1
                fail_ids.append(instance_id)
                break
        if last_tool_use > 0:
            results["use_tools"] += 1
        results["total"] += 1
    print(json.dumps(results, indent=4))

if __name__ == "__main__":
    main()