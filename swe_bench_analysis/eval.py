#!/usr/bin/env python3
"""
A script to parse SWE-agent trajectory files (.traj) and format them in a readable way.
Also retrieves ground truth data from SWE-bench_Lite for the instance.
"""

import argparse
import json
import re
import os
from typing import Dict, Any, List

def get_args():
    parser = argparse.ArgumentParser()
    parser.add_argument('-d','--directory', help='directory of generated trajectories using model')
    parser.add_argument('-g', '--gold_patch', help="gold patches", default="../swe_bench_analysis/output.jsonl")
    parser.add_argument('-o','--output', help='output file name', default="output.jsonl")
    parser.add_argument('-l', '--labels', default="../swe_bench_paths/data/labelled_calls_fixed/")
    return parser.parse_args()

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

def parse_observation(observation):
    dfns = set()
    calls = set()
    def_pattern = r"\s*(?:(?:async\s+)?def|class)\s+([a-zA-Z_][a-zA-Z0-9_]*)\(" # All class, fn, definitions
    fn_call_pattern = r"(?<!\bdef\s)(?<!\bclass\s)([a-zA-Z_][a-zA-Z0-9_]*)\(" # All class, fn calls
    fn_call_pattern_v2 = r"(?<!\bdef\s_)(?<!\bclass\s_)([a-zA-Z_][a-zA-Z0-9_]*)\(" # All class, fn calls
    dfns.update(re.findall(def_pattern, observation, re.MULTILINE))
    calls.update(set(re.findall(fn_call_pattern, observation)) & set(re.findall(fn_call_pattern_v2, observation)))
    to_remove = set()
    for dfn in dfns:
        if '__' in dfn:
            to_remove.add(dfn)
    for dfn in to_remove:
        dfns.remove(dfn)
    return dfns, calls

def get_view_sequence(formatted_steps):
    """
    Given parsed trajectory (list of dictionaries, with one dictionary per step) it finds
    the explored files and returns it in a form of {file_name: [[start, end], [start, end], ...]}
    """
    view_sequence = []
    view_dictionary = {}
    for step in formatted_steps:
        action = step.get("action")
        if "str_replace_editor view" in action and ".py" in action:
            # Example: str_replace_editor view /testbed/astropy/io/ascii/rst.py --view_range 59 66
            action_components = action.split()
            file_name = action_components[2]
            lines_found = False
            # If its viewing the entire file and the observation is not truncated
            if len(action_components) == 3:
                if not "<NOTE>This file is too large to display entirely." in step.get("observation"):
                    line_range = (1, 100000)
                    lines_found = True
            # If --view_range is included then we know exactly the range to add
            else:
                if len(action_components) == 6:
                    if int(action_components[-1]) > 0:
                        line_range = ([int(action_components[-2]), int(action_components[-1])])
                    elif int(action_components[-1]) == -1:
                        line_range = ([int(action_components[-2]), 100000])
                    if line_range[0] > 0 and line_range[0] < line_range[1]:
                        lines_found = True
            # We only add to the view sequence if we have a valid view. In other words, we give lenience towards
            # viewing 1) full, abbreviated files and 2) failed view commands with invalid arguments.
            if lines_found:
                key = f'{file_name}::{line_range[0]}-{line_range[1]}'
                dfns, calls = parse_observation(step.get("observation"))
                view_sequence.append(key)
                view_dictionary[key] = {"dfns": dfns, "calls": calls}
                # print(key)
                # print("Dfns:", dfns)
                # print("Calls", calls)
    return view_sequence, view_dictionary

def get_exploration(formatted_steps):
    """
    Given parsed trajectory (list of dictionaries, with one dictionary per step) it finds
    the explored files and returns it in a form of {file_name: [[start, end], [start, end], ...]}
    """
    view_dictionary = {}
    for step in formatted_steps:
        action = step.get("action")
        if "str_replace_editor view" in action and ".py" in action and "reproduce" not in action:
            # Example: str_replace_editor view /testbed/astropy/io/ascii/rst.py --view_range 59 66
            action_components = action.split()
            file_name = action_components[2]
            lines_found = False
            # If its viewing the entire file and the observation is not truncated
            if len(action_components) == 3:
                if not "<NOTE>This file is too large to display entirely." in step.get("observation"):
                    line_range = (1, 100000)
                    lines_found = True
            # If --view_range is included then we know exactly the range to add
            else:
                if len(action_components) == 6:
                    if int(action_components[-1]) > 0:
                        line_range = ([int(action_components[-2]), int(action_components[-1])])
                    elif int(action_components[-1]) == -1:
                        line_range = ([int(action_components[-2]), 10000])
                    if line_range[0] > 0 and line_range[0] < line_range[1]:
                        lines_found = True
            # We only add to the view sequence if we have a valid view. In other words, we give lenience towards
            # viewing 1) full, abbreviated files and 2) failed view commands with invalid arguments.
            if lines_found:
                if file_name not in view_dictionary:
                    view_dictionary[file_name] = []
                view_dictionary[file_name].append(list(line_range))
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

def clean_ground_truth_calls(label):
    """
    Clean up stack trace string.
    """
    ground_truth_calls = label["code"].strip().split("\n")
    if "" in ground_truth_calls:
        ground_truth_calls.remove("")
    for i in range(len(ground_truth_calls)-1, -1, -1):
        if "<" in ground_truth_calls[i] and ">" in ground_truth_calls[i]:
            ground_truth_calls.pop(i)
    return ground_truth_calls

def local_stats(ground_truth, pred):
    """
    Calculate recall between two file view dictionaries.
    """
    recalls = {}
    for filename in ground_truth:
        if filename in pred:
            output = calculate_explored_percentage(ground_truth[filename], pred[filename])
        elif f"/testbed/{filename}" in pred:
            output = calculate_explored_percentage(ground_truth[filename], pred[f"/testbed/{filename}"])
        # If the prediction viewed none of the file
        else:
            output = {"recall": 0, "lines_seen": 0, "total_lines": len(range_to_set(ground_truth[filename]))}
        recalls[filename] = output
    return recalls

def check_contain(file_line_range, file_line):
    """
    Check if a file line range in form `file::a-b` contains a file line in form `file::c`.
    """
    filename1, linerange = file_line_range.split("::")
    try:
        lineno1, lineno2 = linerange.split("-")
    except Exception as e:
        print(f"Tried to split but failed: {file_line}")
        return False
    lineno1, lineno2 = int(lineno1), int(lineno2)
    if "/testbed/" in filename1:
        filename1 = filename1[len("/testbed/"):]

    file_line_split = file_line.split("::")
    filename2, lineno = file_line_split[0], file_line_split[1]
    if "/testbed/" in filename2:
        filename2 = filename2[len("/testbed/"):]
    try:
        lineno = int(lineno)
    except Exception as e:
        print(f'Tried to check this as a ground truth in a trace but failed: {file_line}')
        return False
    # Could have a more robust check that the same files are being referenced here since test_script.py and script.py would
    # be matched. But that is okay here because each filename is long with /.
    filename2 = filename2.replace("\\", "/").replace("//", "/")
    filename1 = filename1.replace("\\", "/").replace("//", "/")
    # print(filename1, filename2)
    return filename2.endswith(filename1) and (lineno >= lineno1 and lineno <= lineno2)

def dedup(call_path):
    """
    Remove duplicate calls (recursive) from a call path.
    """
    seen_calls = set()
    for i in range(len(call_path)-1, -1, -1):
        if call_path[i] in seen_calls:
            call_path.pop(i)
        else:
            element = call_path[i]
            seen_calls.add(element)

def check_path_located(call_path_file, view_seq, call_def, context):
    """
    For every target function in `call_path_file`, find how many have had
    paths located.
    """
    with open(call_path_file, "r") as f:
        path_list = [json.loads(line) for line in f.readlines()]
    n_paths_found = 0
    n_path_and_target_found = 0
    for i, path_dict in enumerate(path_list): # Iterate per target fn
        # Isolate the function name
        fn_call_name = path_dict["fn"].split(".")[-1]
        print(str(i), call_path_file)
        seen_calls = set()
        # The context counts as seen call since the model can use it to inform what
        # function to look at.
        seen_calls.add(context)
        if fn_call_name in context:
            # We do not set seen_call to True if its seen in the context because
            # if the view_seq is 0, then the model never considers what its given. So
            # we do not count it.
            print("   Found call in context")
        seen_call = False
        seen_def = False
        for i, view in enumerate(view_seq):
            # If target fn is defined in this view and it has been called before, then increment the counter for both a path
            # and the target fn being found. Set seen_call since call could be seen in context.
            if any([fn_call_name in call for call in call_def[view]["dfns"]]) and any([fn_call_name in call for call in seen_calls]):
                print("   A: Found call and def")
                n_path_and_target_found += 1
                seen_call = True
                seen_def = True
                break
            # Mark that saw a call to the target fn
            elif any([fn_call_name in call for call in seen_calls]) and not seen_call:
                print("   B: Found call")
                seen_call = True
            # Mark that saw the def of the target fn
            elif any([fn_call_name in call for call in call_def[view]["dfns"]]) and not seen_def:
                print("   C: Found def")
                seen_def = True
            # Update the seen calls at the end of the iteration so the check does not consider calls seen
            # concurrently with the definition.
            seen_calls.update(call_def[view]["calls"])
        if seen_call:
            n_paths_found += 1
    print("==========")
    # TODO: Try again with n_path_and_target_found
    return n_paths_found / len(path_list)

def main_locate_path():
    args = get_args()
    ### Look at specified directory
    subfolders = sorted(os.listdir(args.directory))
    predictions = {}
    for instance_id in subfolders:
        if not os.path.isfile(os.path.join(args.labels, instance_id, f'results.jsonl')) or \
            not has_ground_truth(os.path.join(args.labels, instance_id, f'results.jsonl')):
            continue
        traj_path = os.path.join(args.directory, instance_id, f"{instance_id}.traj")
        if not os.path.isfile(traj_path):
            continue
        with open(traj_path, 'r') as f:
            traj_data = json.load(f)
            context = traj_data["trajectory"][0]["messages"][1]["content"][0]["text"]
        # Parse trajectory
        formatted_steps = parse_trajectory(traj_path)
        # Get exploration results
        view_sequence, call_def = get_view_sequence(formatted_steps)
        # Get recall
        results_file = os.path.join(args.labels, instance_id, f'results.jsonl')
        path_recall = check_path_located(results_file, view_sequence, call_def, context)
        if path_recall is not None:
            predictions[instance_id] = {
                "path_recall": path_recall
            }
    print(f"Avg Path Recall ({len(predictions)}): {sum([v["path_recall"] for k, v in predictions.items()]) / len(predictions)}")

def main_patch_recall() -> None:
    args = get_args()
    ### Pull trace instances to analyze as well
    trace_ids = set()
    with open("../swe_bench_traces/labels.jsonl", "r") as f:
        labels = [json.loads(line) for line in f.readlines()]
        for label in labels:
            ground_truth_calls = clean_ground_truth_calls(label)
            if len(ground_truth_calls) != 0:
                trace_ids.add(label["id"])

    ### Look at specified directory
    subfolders = sorted(os.listdir(args.directory))
    predictions = {}
    ### Get dictionary of model's explored files for every instance
    with open(args.report, "r") as f:
        sb_report = json.load(f)
    with open(args.gold_patch, "r") as f:
        gold_patches = json.load(f)
    for instance_id in subfolders:
        traj_path = os.path.join(args.directory, instance_id, f"{instance_id}.traj")
        if not os.path.isfile(traj_path):
            continue
        # Parse trajectory
        formatted_steps = parse_trajectory(traj_path)
        # Get exploration results
        view_dictionary = get_exploration(formatted_steps)
        # Get recall
        patch_recall = local_stats(gold_patches[instance_id], view_dictionary)
        predictions[instance_id] = {
            "recall": sum([res["recall"] for filename, res in patch_recall.items()]) / len(patch_recall),
            "recall_dict": patch_recall,
        }
    print(f"Total Predictions:", len(predictions))
    print(f'Recall: {sum([res["recall"] for instance, res in predictions.items()]) / len(predictions)}')
    print(f"Total Instances with Trace:", len([instance for instance in predictions if instance in trace_ids]))
    print(f'Trace Recall: {sum([res["recall"] for instance, res in predictions.items() if instance in trace_ids]) / len([instance for instance in predictions if instance in trace_ids])}')

if __name__ == "__main__":
    main_locate_path()