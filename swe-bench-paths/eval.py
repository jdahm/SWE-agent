#!/usr/bin/env python3
"""
A script to parse SWE-agent trajectory files (.traj) and format them in a readable way.
Also retrieves ground truth data from SWE-bench_Lite for the instance.
"""

import argparse
import json
import os
from typing import Dict, Any, List

def get_args():
    parser = argparse.ArgumentParser()
    parser.add_argument('-d','--directory', help='directory of generated trajectories')
    parser.add_argument('-l', '--labels', help="directory defining ground truth folders")
    parser.add_argument('-o','--output', help='output file name', default="swe-bench-paths/output.jsonl")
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
        # Only include steps that have at least an action or response
        if formatted_step["action"] or formatted_step["response"]:
            formatted_steps.append(formatted_step)

    return formatted_steps

def get_exploration(formatted_steps):
    """
    Given parsed trajectory (list of dictionaries, with one dictionary per step) it finds
    the explored files and returns it in a form of {file_name: [[start, end], [start, end], ...]}
    """
    view_dictionary = {}
    for step in formatted_steps:
        action = step.get("action")
        if "view" in action:
            # Example: str_replace_editor view /testbed/astropy/io/ascii/rst.py --view_range 59 66
            action_components = action.split()
            file_name = action_components[2]
            if file_name not in view_dictionary:
                view_dictionary[file_name] = []
            # If its viewing the entire file and the observation is not truncated
            if len(action_components) == 3:
                if not "<NOTE>This file is too large to display entirely." in step.get("observation"):
                    view_dictionary[file_name].append("full")
            # If --view_range is included then we know exactly the range to add
            else:
                assert len(action_components) == 6
                view_dictionary[file_name].append([int(action_components[-2]), int(action_components[-1])])
    return view_dictionary

def range_to_set(ranges):
    """
    Convert a list of [start, end] ranges to a set of line numbers.
    """
    return set(line for start, end in ranges for line in range(start, end + 1))

def calculate_explored_percentage(target_ranges, explored_ranges):
    """
    Given two sets of explored line numbers, get the recall, and # of lines seen, and total # of lines.
    """
    target_lines = range_to_set(target_ranges)
    explored_lines = range_to_set(explored_ranges)
    explored_target_lines = target_lines & explored_lines  # Intersection
    return {"recall": len(explored_target_lines) / len(target_lines), 
            "lines_seen": len(explored_target_lines), 
            "total_lines": len(target_lines)}

def has_ground_truth(file_path):
    """
    Check if a true label result.jsonl file for an instance actually contains a ground truth path
    """
    with open(file_path, "r") as f:
        results = f.readlines() # Each line is a dictionary with `paths` key, one per function
    # Initialize as invalid
    success = 0
    for i, res in enumerate(results): # Check each res because a call path may only be found for one function
        if res.strip() == "" or json.loads(res).get("paths") is None or len(json.loads(res).get("paths")) == 0:
            continue
        # If call path found
        else:
            success = 1
    return success == 1

def main() -> None:
    args = get_args()
    subfolders = sorted(os.listdir(args.directory))
    predictions = {}
    ### Get dictionary of explored files for every 
    for instance_id in subfolders:
        traj_path = os.path.join(args.directory, instance_id, f"{instance_id}.traj")
        if not os.path.isfile(traj_path):
            continue
        # Parse trajectory
        formatted_steps = parse_trajectory(traj_path)
        # Get exploration results
        view_dictionary = get_exploration(formatted_steps)
        predictions[instance_id] = view_dictionary
    
    ### Evaluate
    eval_file = open(args.output, "w")
    total_direct_recall = []
    total_indirect_recall = []
    for instance_id in predictions:
        pred = predictions[instance_id]
        if not os.path.isfile(os.path.join(args.labels, instance_id, f'results.jsonl')) or \
            not has_ground_truth(os.path.join(args.labels, instance_id, f'results.jsonl')):
            continue

        # Get ground truth data
        # {"status": "direct", "data": {"/testbed/astropy/wcs/wcs.py": [[1208, 1278], [1214, 1233], [1349, 1418]]}}
        # {"status": "indirect", "data": {"/testbed/astropy/wcs/wcs.py": [[2683, 2698], [608, 656]], "/testbed/astropy/wcs/utils.py": [[174, 178]]}}
        with open(f'{args.labels}/{instance_id}/ground_truth.jsonl', 'r') as f:
            pred_content = f.readlines()
        ground_truth = json.loads(pred_content[0])["data"] 
        indirect_ground_truth = json.loads(pred_content[1])["data"]

        # Get recall for every file that is directly and indirectly relevant
        instance_results_direct = {}
        instance_results_indirect = {}
        n_missed_direct_files = 0
        n_missed_indirect_files = 0
        for dictionary, relevance, instance_results in [(ground_truth, "direct", instance_results_direct), (indirect_ground_truth, "indirect", instance_results_indirect)]:
            for filename in dictionary:
                instance_results[filename] = {"recall": 0, "lines_seen": 0, "total_lines": len(range_to_set(dictionary[filename]))}
                if filename in pred:
                    if "full" in pred[filename]:
                        instance_results[filename]["recall"] = 1
                        instance_results[filename]["lines_seen"] = instance_results[filename]["total_lines"]
                    else:
                        instance_results[filename] = calculate_explored_percentage(dictionary[filename], pred[filename])
                else:
                    if relevance == "direct":
                        n_missed_direct_files += 1
                    else:
                        n_missed_indirect_files += 1

        # Get summary statistics across all relevant files for this instance
        try:
            direct_recall = sum([r["lines_seen"] for r in instance_results_direct.values()]) / sum([r["total_lines"] for r in instance_results_direct.values()])
        except ZeroDivisionError:
            print(instance_results)
            print(instance_id)
            direct_recall = -1
        try:
            indirect_recall = sum([r["lines_seen"] for r in instance_results_indirect.values()]) /  sum([r["total_lines"] for r in instance_results_indirect.values()])
        except ZeroDivisionError:
            print(instance_results)
            print(instance_id)
            indirect_recall = -1

        # Save results
        eval_file.write(json.dumps({"instance_id": instance_id,
                                    "direct_recall": direct_recall, 
                                    "indirect_recall": indirect_recall, 
                                    "n_missed_direct_files": n_missed_direct_files, 
                                    "n_missed_indirect_files": n_missed_indirect_files, 
                                    "results_direct": instance_results_direct,
                                    "results_indirect": instance_results_indirect}) + "\n")
        
        # Update global summary statistics
        if direct_recall != -1:
            total_direct_recall.append(direct_recall)
        if indirect_recall != -1:
            total_indirect_recall.append(indirect_recall)
    eval_file.close()
    print(f'Direct Recall: {sum(total_direct_recall) / len(total_direct_recall)}')
    print(f'Indirect Recall: {sum(total_indirect_recall) / len(total_indirect_recall)}')

if __name__ == "__main__":
    main()