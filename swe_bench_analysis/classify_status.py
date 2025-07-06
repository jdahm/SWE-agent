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
    results = {}
    subfolders = sorted(os.listdir(args.directory))
    counts = {"context": 0, "solve": 0, "both": 0}
    for instance_id in tqdm(subfolders):
        traj_path = os.path.join(args.directory, instance_id, f"{instance_id}.traj")
        if not os.path.isfile(traj_path):
            continue
        with open(traj_path, "r") as f:
            traj_dict = json.load(f)
        tool_calls = []
        use_solve = False
        use_compress = False
        for section in traj_dict["trajectory"]:
            text = section["response"]
            compress_match = re.findall(r"<analysis>.*?</summary>", text, re.DOTALL)
            analysis_match = re.findall(r"<analysis>.*?</analysis>", text, re.DOTALL)
            if len(compress_match) > 0:
                tool_calls.append(compress_match[0])
                use_compress = True
            elif len(analysis_match) > 0:
                tool_calls.append(analysis_match[0])
                use_solve = True
        if use_compress and use_solve:
            counts["both"] += 1
        elif use_compress:
            counts["context"] += 1
        elif use_solve:
            counts["solve"] += 1
        results[instance_id] = tool_calls
    with open(os.path.join(args.directory, "tools.txt"), "w") as f:
        for instance_id in results:
            f.write(instance_id + "\n")
            f.write("\n------\n".join(results[instance_id]))
            f.write("\n\n=====\n\n")
    print(counts)

if __name__ == "__main__":
    main()