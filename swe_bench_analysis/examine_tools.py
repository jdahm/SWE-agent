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
    results = {"ids": {}, "counts": {}}
    subfolders = sorted(os.listdir(args.directory))
    for instance_id in subfolders:
        traj_path = os.path.join(args.directory, instance_id, f"{instance_id}.traj")
        if not os.path.isfile(traj_path):
            continue
        with open(traj_path, "r") as f:
            try:
                traj_dict = json.load(f)
            except json.JSONDecodeError as e:
                continue
        exit_status = traj_dict["info"]["exit_status"]
        if exit_status not in results["counts"]:
            results["counts"][exit_status] = 0
            results["ids"][exit_status] = []
        results["counts"][exit_status] += 1
        results["ids"][exit_status].append(instance_id)
    with open(os.path.join(args.directory, "statuses.json"), "w") as f:
        json.dump(results, f, indent=4)

    print(json.dumps(results, indent=4))

if __name__ == "__main__":
    main()