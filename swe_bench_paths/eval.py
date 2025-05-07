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
    parser.add_argument('-d','--directory', help='directory of generated trajectories using model')
    parser.add_argument('-l', '--labels', help="directory containing ground truth call paths", default="./data/labelled_calls_fixed")
    parser.add_argument('-r', '--report', help="swebench performance report using model")
    parser.add_argument('-o','--output', help='output file name', default="output.jsonl")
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

def split_ground_truth(ground_truth, target_fns):
    target_fn_truth = {}
    to_remove = set()
    for target_fn in target_fns:
        # Split target function into components
        filename, lineno, _ = target_fn.split("::")
        lineno = int(lineno)
        if filename in ground_truth:
            for linerange in ground_truth[filename]:
                # If the linerange is part of the target function, then move
                # it into a new ground truth dictionary
                if lineno >= linerange[0] and lineno <= linerange[1]:
                    if filename not in target_fn_truth:
                        target_fn_truth[filename] = []
                    target_fn_truth[filename].append(linerange)
                    ground_truth[filename].remove(linerange)
                    if len(ground_truth[filename]) == 0:
                        to_remove.add(filename)
    # Remove completely transferred files from the original ground truth
    for filename in to_remove:
        ground_truth.pop(filename)
    return ground_truth, target_fn_truth

def local_stats(ground_truth, pred):
    recalls = {}
    for filename in ground_truth:
        if filename in pred:
            output = calculate_explored_percentage(ground_truth[filename], pred[filename])
        # If the prediction viewed none of the file
        else:
            output = {"recall": 0, "lines_seen": 0, "total_lines": len(range_to_set(ground_truth[filename]))}
        recalls[filename] = output
    return recalls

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
    outputs = []
    for instance_id in predictions:
        pred = predictions[instance_id]
        if not os.path.isfile(os.path.join(args.labels, instance_id, f'results.jsonl')) or \
            not has_ground_truth(os.path.join(args.labels, instance_id, f'results.jsonl')):
            continue
        else:
            with open(os.path.join(args.labels, instance_id, f'results.jsonl'), "r") as f:
                results_content = f.readlines()
                target_fns = set()
                for res in results_content:
                    res_dict = json.loads(res)
                    if len(res_dict.get("paths")) > 0:
                        target_fns.add(res_dict.get("paths")[0][-1])

        # Get ground truth data
        # {"status": "direct", "data": {"/testbed/astropy/wcs/wcs.py": [[1208, 1278], [1214, 1233], [1349, 1418]]}}
        # {"status": "indirect", "data": {"/testbed/astropy/wcs/wcs.py": [[2683, 2698], [608, 656]], "/testbed/astropy/wcs/utils.py": [[174, 178]]}}
        with open(f'{args.labels}/{instance_id}/ground_truth.jsonl', 'r') as f:
            pred_content = f.readlines()
        direct_ground_truth = json.loads(pred_content[0])["data"] 
        indirect_ground_truth = json.loads(pred_content[1])["data"]

        # Get recall for every file that is directly and indirectly relevant
        from copy import deepcopy
        for ground_truth, relevance in [(direct_ground_truth, "direct"), (indirect_ground_truth, "indirect")]:
            if relevance == "direct":
                other_fn_truth, target_fn_truth = split_ground_truth(deepcopy(ground_truth), target_fns)
                other_fn_results = local_stats(other_fn_truth, pred)
                target_fn_results = local_stats(target_fn_truth, pred)
            else:
                indirect_fn_results = local_stats(ground_truth, pred)

        # Get summary statistics across all relevant files for this instance
        try:
            other_fn_recall = sum([r["lines_seen"] for r in other_fn_results.values()]) / sum([r["total_lines"] for r in other_fn_results.values()])
        except ZeroDivisionError:
            print(f"{instance_id}: all {len(target_fns)} directly relevant functions are target functions")
            other_fn_recall = 1
        try:
            target_fn_recall = sum([r["lines_seen"] for r in target_fn_results.values()]) / sum([r["total_lines"] for r in target_fn_results.values()])
        except ZeroDivisionError:
            print(f"{instance_id}: failure because target functions not found in any paths")
            continue
        indirect_recall = sum([r["lines_seen"] for r in indirect_fn_results.values()]) /  sum([r["total_lines"] for r in indirect_fn_results.values()])

        # Save results
        score = 0.5*target_fn_recall + 0.25*other_fn_recall + 0.25*indirect_recall
        output_dict = {"instance_id": instance_id,
                        "solved": instance_id in sb_report["resolved_ids"],
                        "score": score,
                        "target_direct_recall": target_fn_recall, 
                        "other_direct_recall": other_fn_recall, 
                        "indirect_recall": indirect_recall, 
                        "target_results_direct": target_fn_results,
                        "other_results_direct": other_fn_results,
                        "results_indirect": indirect_fn_results}
        eval_file.write(json.dumps(output_dict) + "\n")
        outputs.append(output_dict)
    eval_file.close()

    # Summary statistics
    score_solved = [i["score"] for i in outputs if i["solved"]]
    score_unsolved = [i["score"] for i in outputs if not i["solved"]]
    trace_samples = [i for i in outputs if i["instance_id"] in trace_ids]
    print("Accuracy:", len(score_solved) / (len(score_solved) + len(score_unsolved)))
    print("Solved:", len(score_solved))
    print("\tMean Exploration Score:", sum(score_solved) / len(score_solved))
    print("\tMedian Exploration Score:", statistics.median(score_solved))
    print("\tMean Target Recall", (sum([i["target_direct_recall"] for i in outputs if i["solved"]])) / (len(score_solved)))
    print("\tMean Direct Recall", (sum([i["other_direct_recall"] for i in outputs if i["solved"]])) / (len(score_solved)))
    print("\tMean Indirect Recall", (sum([i["indirect_recall"] for i in outputs if i["solved"]])) / (len(score_solved)))
    print("Unsolved:", len(score_unsolved))
    print("\tMean Exploration Score:", sum(score_unsolved) / len(score_unsolved))
    print("\tMedian Exploration Score:", statistics.median(score_unsolved))
    print("\tMean Target Recall", (sum([i["target_direct_recall"] for i in outputs if not i["solved"]])) / (len(score_unsolved)))
    print("\tMean Direct Recall", (sum([i["other_direct_recall"] for i in outputs if not i["solved"]])) / (len(score_unsolved)))
    print("\tMean Indirect Recall", (sum([i["indirect_recall"] for i in outputs if not i["solved"]])) / (len(score_unsolved)))
    print("Instances with Stack Trace:", len(trace_samples))
    print("\tMean Target Recall", (sum([i["target_direct_recall"] for i in trace_samples])) / (len(trace_samples)))
    print("\tMean Direct Recall", (sum([i["other_direct_recall"] for i in trace_samples])) / (len(trace_samples)))
    print("\tMean Indirect Recall", (sum([i["indirect_recall"] for i in trace_samples])) / (len(trace_samples)))
    print("Overall:")
    print("\tMean Exploration Score", (sum([i["score"] for i in outputs])) / (len(outputs)))
    print("\tMean Target Recall", (sum([i["target_direct_recall"] for i in outputs])) / (len(outputs)))
    print("\tMean Direct Recall", (sum([i["other_direct_recall"] for i in outputs])) / (len(outputs)))
    print("\tMean Indirect Recall", (sum([i["indirect_recall"] for i in outputs])) / (len(outputs)))

if __name__ == "__main__":
    main()