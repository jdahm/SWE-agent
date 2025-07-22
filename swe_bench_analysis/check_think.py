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

def main():
    args = get_args()
    subfolders = sorted(os.listdir(args.directory))
    used_reasoning_avgs = []
    bad_think_step_avgs = []
    print(f"===== {args.directory} =====")
    for instance_id in tqdm(subfolders):
        traj_path = os.path.join(args.directory, instance_id, f"{instance_id}.traj")
        if not os.path.isfile(traj_path):
            continue
        with open(traj_path, "r") as f:
            traj_dict = json.load(f)
        instance_count = 0
        start_think_count = 0
        end_think_count = 0
        editing = False
        total_editing_calls = 0
        for section in traj_dict["history"]:
            if section["role"] == "assistant" and editing:
                total_editing_calls += 1
                text = section["content"]
                for line in text.splitlines():
                    if "<think>" not in line and "</think>" not in line and line.strip() != "":
                        instance_count += 1
                        # print(line)
                        break
                if "<think>" in text:
                    start_think_count += 1
                if "</think>" in text:
                    end_think_count += 1
            else:
                if section["role"] == "user" and "Can you help me implement the necessary changes to the repository" in section["content"][0]["text"]:
                    editing = True
                    # print("HOORRAY")
        if total_editing_calls > 0:
            used_reasoning_avgs.append(instance_count / total_editing_calls)
        if start_think_count > 0:
            bad_think_step_avgs.append(end_think_count / start_think_count)
    print("avg ratio of edit steps per instance that had reasoning:", sum(used_reasoning_avgs) / len(used_reasoning_avgs))
    if len(bad_think_step_avgs) > 0:
        print("avg ratio of edit steps per instance with well formed reasoning, given <think>:", sum(bad_think_step_avgs) / len(bad_think_step_avgs))
    else:
        print("avg ratio of edit steps per instance with well formed reasoning, given <think>: n/a")

if __name__ == "__main__":
    main()