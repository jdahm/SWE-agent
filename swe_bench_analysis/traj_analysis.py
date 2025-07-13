import argparse
import json
import re
import random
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
    desired = []
    avg_view = {"correct": [], "incorrect": [], "all": []}
    avg_edits = {"correct": [], "incorrect": [], "all": []}
    avg_length = {"correct": [], "incorrect": [], "all": []}
    avg_edit_cmd = {"correct": [], "incorrect": [], "all": []}
    dir_name = args.directory.rstrip('/').split('/')[-1]
    instance_file = "/weka/oe-adapt-default/ethans/datagen/datagen/data/data_expts/simple_bug_full_v1/data/ft_hermes_distill_swesmith_think.jsonl"
    report_file = "/weka/oe-adapt-default/ethans/datagen/datagen/data/data_expts/simple_bug_full_v1/trajs/distill/report.json" # f"/weka/oe-adapt-default/ethans/SWE-agent/sb-cli-reports/swe-bench_lite__test__{dir_name}.json"
    report = None
    if os.path.isfile(report_file):
        with open(report_file, "r") as f:
            report = json.load(f)
    # if len(subfolders) > 1000:
    #     subfolders = random.sample(subfolders, 1000)
    for instance_id in tqdm(subfolders):
        traj_path = os.path.join(args.directory, instance_id, f"{instance_id}.traj")
        if not os.path.isfile(traj_path):
            continue
        formatted_steps = parse_trajectory(traj_path)
        last_view = 0
        total_edits = 0
        str_replace_len = []
        for i, step in enumerate(formatted_steps):
            if "str_replace_editor view" in step.get("action"):
                last_view = i
            if "str_replace_editor str_replace" in step.get("action"):
                total_edits += 1
                str_replace_len.append(len(step.get("action")))
        if report:
            key = "correct" if instance_id in report["resolved_ids"] else "incorrect"
        else:
            key = "all"
        avg_view[key].append(last_view)
        avg_edits[key].append(total_edits)
        avg_length[key].append(len(formatted_steps))
        if len(str_replace_len) > 0:
            avg_edit_cmd[key].append(sum(str_replace_len)/len(str_replace_len))
            if sum(str_replace_len)/len(str_replace_len) < 700 and last_view < 15 and key == "correct":
                desired.append(instance_id)
    new_instances = []
    with open(instance_file, "r") as f:
        instances = [json.loads(line) for line in f.readlines()]
    for instance in instances:
        if instance["instance_id"] in desired:
            instance["masking_indices"] = list(range(len(instance["messages"])))
            new_instances.append(instance)
    new_instance_file = "/weka/oe-adapt-default/ethans/datagen/datagen/data/data_expts/simple_bug_full_v1/data/ft_hermes_distill_swesmith_think_checkmask.jsonl"
    with open(new_instance_file, "w") as f:
        print(len(new_instances))
        for instance in new_instances:
            f.write(json.dumps(instance) + "\n")
    if report:
        print(f'Avg Last Search - C: {sum(avg_view["correct"])/len(avg_view["correct"])} I: {sum(avg_view["incorrect"])/len(avg_view["incorrect"])}')
        print(f'Avg Edit Actions - C: {sum(avg_edits["correct"])/len(avg_edits["correct"])} I: {sum(avg_edits["incorrect"])/len(avg_edits["incorrect"])}')
        print(f'Avg Traj Steps - C: {sum(avg_length["correct"])/len(avg_length["correct"])} I: {sum(avg_length["incorrect"])/len(avg_length["incorrect"])}')
        print(f'Avg Edit Cmd Character Len - C: {sum(avg_edit_cmd["correct"])/len(avg_edit_cmd["correct"])} I: {sum(avg_edit_cmd["incorrect"])/len(avg_edit_cmd["incorrect"])}')
    else:
        print(f'Avg Last Search - A: {sum(avg_view["all"])/len(avg_view["all"])}')
        print(f'Avg Edit Actions - A: {sum(avg_edits["all"])/len(avg_edits["all"])}')
        print(f'Avg Traj Steps - A: {sum(avg_length["all"])/len(avg_length["all"])}')
        print(f'Avg Edit Cmd Character Len - A: {sum(avg_edit_cmd["all"])/len(avg_edit_cmd["all"])}')
    print(len(desired))
if __name__ == "__main__":
    main()