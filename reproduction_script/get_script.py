import argparse
import json
import os
import re
from typing import Dict, Any, List
from tqdm import tqdm

from jinja2 import Template

def get_args():
    parser = argparse.ArgumentParser()
    parser.add_argument('-d','--directory', help='directory of generated trajectories using model')
    return parser.parse_args()

def parse_trajectory(traj_path: str):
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

def make_rp_statement(scripts, summary):
    script_list = []
    for script in scripts:
        script_list.append(f"- {script}")
    script_string = "\n".join(script_list)

    prompt = \
    """
I have written the following scripts to demonstrate the issue:
{{scripts}}

{{summary}}
    """
    args = {"scripts": script_string, "summary": summary}
    return Template(prompt).render(**args)

def main():
    args = get_args()
    subfolders = sorted(os.listdir(args.directory))
    reproduction_patches = {}
    skip_id = [
    "django__django-10924", 
    "django__django-13757", 
    "django__django-14997", 
    "django__django-15738", 
    "django__django-15814", 
    "django__django-16255",
    "matplotlib__matplotlib-23314",
    "matplotlib__matplotlib-23964",
    "matplotlib__matplotlib-24334",
    "scikit-learn__scikit-learn-13496",
    "matplotlib__matplotlib-25498",
    "sphinx-doc__sphinx-7686",
    "sphinx-doc__sphinx-8801",
    ]
    for instance_id in tqdm(subfolders):
        if instance_id in skip_id:
            continue
        traj_path = os.path.join(args.directory, instance_id, f"{instance_id}.traj")
        pred_path = os.path.join(args.directory, instance_id, f"{instance_id}.pred")
        if not os.path.isfile(traj_path) or not os.path.isfile(pred_path):
            continue
        with open(traj_path, "r") as f:
            traj_json = json.load(f)
        if traj_json["info"]["exit_status"] != "submitted":
            continue
        traj = parse_trajectory(traj_path)
        created_files = set()
        edited_files = set()
        for step in traj:
            split_action = step["action"].split()
            if len(split_action) == 0:
                continue
            if (split_action[0] == "str_replace_editor" 
                and split_action[1] == "str_replace"):
                if "No replacement was performed." not in step["observation"]:
                    edited_files.add(split_action[2])
            elif (split_action[0] == "str_replace_editor" 
                  and split_action[1] == "create"):
                created_files.add(split_action[2])
        if edited_files.issubset(created_files):
            with open(pred_path, "r") as f:
                pred_json = json.load(f)
            new_files = re.findall(r"/dev\/null\n\+\+\+ b\/(.*?)\n@@", 
                                   pred_json["model_patch"],)
            summary = re.findall(r"<summary>(.*?)</summary>", traj[-1]["response"], re.DOTALL)
            if len(new_files) == 0:
                continue
            # Save dict
            scripts = [file for file in new_files if ".py" in file]
            script_summary = summary[0] if len(summary) > 0 else ""
            reproduction_patches[instance_id] = {"patch": pred_json["model_patch"], 
                                                 "scripts": scripts,
                                                 "rp_statement": make_rp_statement(scripts, script_summary)}
    save_file = os.path.join(args.directory, "rp_patches.json")
    with open(save_file, "w") as f:
        json.dump(reproduction_patches, f, indent=4)
    print(f"Saved {len(reproduction_patches)} reproduction scripts to {save_file}")

if __name__ == "__main__":
    main()
