#!/usr/bin/env python3
"""
A script to parse SWE-agent trajectory files (.traj) and format them in a readable way.
Also retrieves ground truth data from SWE-bench_Lite for the instance.
"""

import argparse
import json
import statistics
import os
from typing import Dict, Any, List

def get_args():
    parser = argparse.ArgumentParser()
    parser.add_argument('-l','--labels', default='./labels.jsonl')
    parser.add_argument('-d', '--directory')
    parser.add_argument('-r', '--report')
    parser.add_argument('-o','--output', help='output file name', default="swe-bench-traces/output.jsonl")
    return parser.parse_args()

def view_dataset(dataset):
    for i in dataset:
        print(f'=====\n{i["id"]}\n{i["code"]}')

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

def get_view_sequence(formatted_steps):
    """
    Given parsed trajectory (list of dictionaries, with one dictionary per step) it finds
    the explored files and returns it in a form of {file_name: [[start, end], [start, end], ...]}
    """
    view_sequence = []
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
                view_sequence.append(f'{file_name}::{line_range[0]}-{line_range[1]}')
    return view_sequence

def check_contain(file_line_range, file_line):
    filename1, linerange = file_line_range.split("::")
    try:
        lineno1, lineno2 = linerange.split("-")
    except Exception as e:
        print(f"Tried to split but failed: {file_line}")
        return False
    lineno1, lineno2 = int(lineno1), int(lineno2)
    if "/testbed/" in filename1:
        filename1 = filename1[len("/testbed/"):]

    filename2, lineno = file_line.split("::")
    try:
        lineno = int(lineno)
    except Exception as e:
        print(f'Tried to check this as a ground truth in a trace but failed: {file_line}')
        return False
    # Could have a more robust check that the same files are being referenced here since test_script.py and script.py would
    # be matched. But that is okay here because each filename is long with /.
    filename2 = filename2.replace("\\", "/").replace("//", "/")
    filename1 = filename1.replace("\\", "/").replace("//", "/")
    return filename2.endswith(filename1) and (lineno >= lineno1 and lineno <= lineno2)

def get_trace_length_backwards(view_sequence, ground_truth_calls):
    max_match_ct = 0
    # Backtrack through ground truth calls and find longest
    # consecutive sequence of file views that rabbit hole along
    # the error trace
    print(view_sequence)
    longest_trace = []
    for idx in range(len(ground_truth_calls)-1, -1, -1):
        current_trace = []
        match_ct = 0
        to_find_idx = idx # Set starting ground truth call to backtrack from
        # print(f"RESET at {ground_truth_calls[to_find_idx]}")
        for view_range in view_sequence:
            # Iterate through the sequence of views. See how many ground truth
            # calls we can capture consecutively through:
            # 1. One view range captures multiple
            # 2. 
            match = False
            while check_contain(view_range, ground_truth_calls[to_find_idx]):
                # print(f"+++ {view_range} {ground_truth_calls[to_find_idx]}")
                match = True
                match_ct += 1
                current_trace = [ground_truth_calls[to_find_idx]] + current_trace
                # Set the next file, linerange to find
                to_find_idx -= 1
                # Move to the next file call to find
                if to_find_idx < 0:
                    break
            if not match:
                # If have not started tracing yet, then its okay if the current
                # view range does not match the ground truth, just proceed to next one
                if match_ct == 0:
                    continue
                else:
                    # If we have started tracing and we hit a view range that does not
                    # match consecutively, then we save the current match count
                    # and reset the match count to 0, and start tracing again, because
                    # there may be a longer match in the view sequence starting from this
                    # to_find_idx, but maybe its later in the view sequence.
                    if match_ct > max_match_ct:
                        max_match_ct = match_ct
                        longest_trace = current_trace
                    current_trace = []
                    match_ct = 0
                    to_find_idx = idx
            # Break out of looping through the view range if reach end of ground truth
            if to_find_idx < 0:
                break
        # Save match count if its the best, good if we never exited from the if not match
        if match_ct > max_match_ct:
            max_match_ct = match_ct
            longest_trace = current_trace
    return max_match_ct, longest_trace

def get_trace_length_forwards(view_sequence, ground_truth_calls):
    max_match_ct = 0
    # Backtrack through ground truth calls and find longest
    # consecutive sequence of file views that rabbit hole along
    # the error trace
    longest_trace = []
    print(ground_truth_calls)
    for idx in range(0, len(ground_truth_calls)):
        current_trace = []
        match_ct = 0
        to_find_idx = idx # Set starting ground truth call to track from
        # print(f"RESET at {ground_truth_calls[to_find_idx]}")
        for view_range in view_sequence:
            # Iterate through the sequence of views. See how many ground truth
            # calls we can capture consecutively through:
            # 1. One view range captures multiple
            # 2. 
            match = False
            # print(len(ground_truth_calls), to_find_idx)
            while check_contain(view_range, ground_truth_calls[to_find_idx]):
                # print(f"+++ {view_range} {ground_truth_calls[to_find_idx]}")
                match = True
                match_ct += 1
                current_trace.append(ground_truth_calls[to_find_idx])
                # Set the next file, linerange to find
                to_find_idx += 1
                # Move to the next file call to find
                if to_find_idx >= len(ground_truth_calls):
                    break
            if not match:
                # If have not started tracing yet, then its okay if the current
                # view range does not match the ground truth, just proceed to next one
                if match_ct == 0:
                    continue
                else:
                    # If we have started tracing and we hit a view range that does not
                    # match consecutively, then we save the current match count
                    # and reset the match count to 0, and start tracing again, because
                    # there may be a longer match in the view sequence starting from this
                    # to_find_idx, but maybe its later in the view sequence.
                    if match_ct > max_match_ct:
                        max_match_ct = match_ct
                        longest_trace = current_trace
                    current_trace = []
                    match_ct = 0
                    to_find_idx = idx
            # Break out of looping through the view range if reach end of ground truth
            if to_find_idx >= len(ground_truth_calls):
                break
        # Save match count if its the best, good if we never exited from the if not match
        if match_ct > max_match_ct:
            longest_trace = current_trace
            max_match_ct = match_ct
    return max_match_ct, longest_trace

def clean_ground_truth_calls(label):
    ground_truth_calls = label["code"].strip().split("\n")
    if "" in ground_truth_calls:
        ground_truth_calls.remove("")
    for i in range(len(ground_truth_calls)-1, -1, -1):
        if "<" in ground_truth_calls[i] and ">" in ground_truth_calls[i]:
            ground_truth_calls.pop(i)
    return ground_truth_calls

def main() -> None:
    args = get_args()
    with open(args.labels, "r") as f:
        labels = [json.loads(line) for line in f.readlines()]
    with open(args.report, "r") as f:
        report = json.load(f)
    # view_dataset(labels)
    subfolders = sorted(os.listdir(args.directory))
    predictions = {}
    ### Get dictionary of model's explored files for every instance
    for instance_id in subfolders:
        # print()
        traj_path = os.path.join(args.directory, instance_id, f"{instance_id}.traj")
        if not os.path.isfile(traj_path):
            continue
        # Parse trajectory
        formatted_steps = parse_trajectory(traj_path)
        # Get exploration results
        view_sequence = get_view_sequence(formatted_steps)
        # print(f'====\n{view_sequence}')
        predictions[instance_id] = view_sequence
    
    ### Evaluate
    results = []
    correct_no_trace = []
    for label in labels:
        ground_truth_calls = clean_ground_truth_calls(label)
        if len(ground_truth_calls) == 0:
            continue
        else:
            # Fix ground truth calls
            for i, call in enumerate(ground_truth_calls):
                if not "::" in call and ":" in call:
                    ground_truth_calls[i] = call.replace(":", "::")
            if label["id"] in predictions:
                # Start iterating
                view_sequence = predictions[label["id"]]
                results.append({"id": label["id"], "recall_backward": 0, "recall_forward": 0, "resolved": False})
                # print(f'######## {label["id"]} ########')
                # print(f"model views: {view_sequence}\n")
                # print(f"actual call trace: {ground_truth_calls}\n")
                match_ct_back, longest_back_trace = get_trace_length_backwards(view_sequence, ground_truth_calls)
                match_ct_forward, longest_forward_trace = get_trace_length_forwards(view_sequence, ground_truth_calls)
                print(f"Id: {label["id"]} Backward Match: {match_ct_back} Forward Match: {match_ct_forward}")
                results[-1]["recall_backward"] = match_ct_back / len(ground_truth_calls)
                results[-1]["recall_forward"] = match_ct_forward / len(ground_truth_calls)
                results[-1]["resolved"] = label["id"] in report["resolved_ids"]
                if results[-1]["resolved"] and results[-1]["recall_forward"] == 0:
                    correct_no_trace.append([label["id"], ground_truth_calls])
    print("================")
    print(correct_no_trace)
    print(f'{len(results)} total - backward: {sum(i["recall_backward"] for i in results) / len(results)}')
    print(f'{len(results)} total - forward: {sum(i["recall_forward"] for i in results) / len(results)}')
    print(f'total: {sum(i["recall_forward"] for i in results) / len(results) + sum(i["recall_backward"] for i in results) / len(results)}')
    print(f'Accuracy on tracing instances: {sum(i["resolved"] for i in results)} / {len(results)} \
        = {sum(i["resolved"] for i in results) / len(results)}')
if __name__ == "__main__":
    main()