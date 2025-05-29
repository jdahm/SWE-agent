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

def parse_trajectory(traj_path: str) -> List[Dict[str, Any]]:
    """
    Parse trajectory file and information of each step.
    """
    with open(traj_path, 'r') as f:
        traj_data = json.load(f)
    
    if "trajectory" in traj_data:
        trajectory = traj_data["trajectory"]
    else:
        print(f"Warning: No 'trajectory' key found in {traj_path}")
        trajectory = traj_data.get("history", [])
    
    formatted_steps = []
    for step in trajectory:
        if not isinstance(step, dict):
            continue
        formatted_step = {
            "action": step.get("action", ""),
            "observation": step.get("observation", ""),
            "response": step.get("response", ""),
        }
        ## Only include steps that have at least an action or response
        # if formatted_step["action"] or formatted_step["response"]:
        formatted_steps.append(formatted_step)

    return formatted_steps

def main():
    args = get_args()
    subfolders = sorted(os.listdir(args.directory))
    avg_view = {"correct": [], "incorrect": []}
    avg_edits = {"correct": [], "incorrect": []}
    avg_length = {"correct": [], "incorrect": []}
    dir_name = args.directory.rstrip('/').split('/')[-1]
    with open(f"/weka/oe-adapt-default/ethans/SWE-agent/sb-cli-reports/swe-bench_lite__test__{dir_name}.json", "r") as f:
        report = json.load(f)
    for instance_id in subfolders:
        traj_path = os.path.join(args.directory, instance_id, f"{instance_id}.traj")
        if not os.path.isfile(traj_path):
            continue
        formatted_steps = parse_trajectory(traj_path)
        last_view = 0
        total_edits = 0
        for i, step in enumerate(formatted_steps):
            if "str_replace_editor view" in step.get("action"):
                last_view = i
            if "str_replace_editor str_replace" in step.get("action"):
                total_edits += 1
        key = "correct" if instance_id in report["resolved_ids"] else "incorrect"
        avg_view[key].append(last_view)
        avg_edits[key].append(total_edits)
        avg_length[key].append(len(formatted_steps))
    print(f'Avg Last Search - C: {sum(avg_view["correct"])/len(avg_view["correct"])} I: {sum(avg_view["incorrect"])/len(avg_view["incorrect"])}')
    print(f'Avg Edit Actions - C: {sum(avg_edits["correct"])/len(avg_edits["correct"])} I: {sum(avg_edits["incorrect"])/len(avg_edits["incorrect"])}')
    print(f'Avg Traj Len - C: {sum(avg_length["correct"])/len(avg_length["correct"])} I: {sum(avg_length["incorrect"])/len(avg_length["incorrect"])}')

if __name__ == "__main__":
    main()