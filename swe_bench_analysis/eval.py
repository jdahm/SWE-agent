#!/usr/bin/env python3
"""
A script to parse SWE-agent trajectory files (.traj) and format them in a readable way.
Also retrieves ground truth data from SWE-bench_Lite for the instance.
"""

import anthropic
import argparse
import json
import re
import os
from typing import Dict, Any, List
from tqdm import tqdm

from extract import get_hunk_count

def get_args():
    parser = argparse.ArgumentParser()
    parser.add_argument('-d','--directory', help='directory of generated trajectories using model')
    parser.add_argument('-g', '--gold_patch', help="gold patches", default="../swe_bench_analysis/verified_patch_line_ranges.jsonl")
    parser.add_argument('-o','--output', help='output file name', default="output.jsonl")
    parser.add_argument('-l', '--labels', default="../swe_bench_paths/data/labelled_calls_fixed/")
    parser.add_argument('-c', '--call_path_dir', default="../swe_bench_paths/data/labelled_calls_fixed/")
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
        ## Only include steps that have at least an action or response
        # if formatted_step["action"] or formatted_step["response"]:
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
        action = step.get("action", "")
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
    return filename2.endswith(filename1) and (lineno >= lineno1-3 and lineno <= lineno2+3)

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

### Checking for whether the call path to function has been hit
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
            if any([fn_call_name in call for call in call_def[view]["dfns"]]) and any([fn_call_name in call for call in seen_calls]) and len(call_def[view]["dfns"]) <= 3:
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
    print(n_paths_found, len(path_list))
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
            # print(traj_data["trajectory"][0]["messages"][1]["content"])
            try:
                context = traj_data["trajectory"][0]["messages"][1]["content"][0]["text"]
            except TypeError:
                context = traj_data["trajectory"][0]["messages"][1]["content"]
        # Parse trajectory
        formatted_steps = parse_trajectory(traj_path)
        # Get exploration results
        view_sequence, call_def = get_view_sequence(formatted_steps)
        print(len(view_sequence))
        # Get recall
        results_file = os.path.join(args.labels, instance_id, f'results.jsonl')
        path_recall = check_path_located(results_file, view_sequence, call_def, context)
        if path_recall is not None:
            predictions[instance_id] = {
                "path_recall": path_recall
            }
    print(f"Avg Path Recall ({len(predictions)}): {sum([v["path_recall"] for k, v in predictions.items()]) / len(predictions)}")

### Full eval on whether target patch has been seen
def check_response(response_one, response_two):
    r1_set = set(response_one.split())
    r2_set = set(response_two.split())
    return len(r1_set & r2_set) / len(r2_set) > 0.9

def find_repetition(formatted_steps):
    longest = 1
    cur_count = 0
    cur_action = None
    cur_response = None
    for step in formatted_steps:
        if cur_action is None and cur_response is None:
            cur_action = step.get("action")
            cur_response = step.get("response")
            cur_count += 1
        elif step.get("action") == cur_action and check_response(cur_response, step.get("response")):
            cur_count += 1
        else:
            if cur_count > longest:
                longest = cur_count
            cur_count = 0
            cur_action = step.get("action")
            cur_response = step.get("response")
    return longest


def main_patch_recall() -> None:
    """
    args.gold_patch is output.jsonl here
    args.directory is generation directory
    """
    args = get_args()
    print("Loaded args...")
    ### Pull trace instances to analyze as well
    # trace_ids = set()
    # with open("../swe_bench_traces/labels.jsonl", "r") as f:
    #     labels = [json.loads(line) for line in f.readlines()]
    #     for label in labels:
    #         ground_truth_calls = clean_ground_truth_calls(label)
    #         if len(ground_truth_calls) != 0:
    #             trace_ids.add(label["id"])

    ### Look at specified directory
    subfolders = sorted(os.listdir(args.directory))
    predictions = {}
    ### Get dictionary of model's explored files for every instance
    with open(args.gold_patch, "r") as f:
        gold_patches = json.load(f)
    i = 0
    print("Loaded gold patches...")
    for instance_id in subfolders:
        traj_path = os.path.join(args.directory, instance_id, f"{instance_id}.traj")
        if not os.path.isfile(traj_path):
            continue
        print(instance_id)
        # Parse trajectory
        formatted_steps = parse_trajectory(traj_path)
        # Get exploration results
        view_dictionary = get_exploration(formatted_steps)
        # Get recall
        patch_recall = local_stats(gold_patches[instance_id], view_dictionary)
        predictions[instance_id] = {
            "recall": sum([res["recall"] for filename, res in patch_recall.items()]) / len(patch_recall),
            "recall_dict": patch_recall,
            "length": len(formatted_steps),
            # "repetition": find_repetition(formatted_steps),
        }
        print(f"\t{predictions[instance_id]['recall']}")
        # i += 1
        # if i == 100:
        #     break
    print(f"Total Predictions:", len(predictions))
    print(f'Recall: {sum([res["recall"] for instance, res in predictions.items()]) / len(predictions)}')
    # print(f"Total Instances with Trace:", len([instance for instance in predictions if instance in trace_ids]))
    # print(f'Trace Recall: {sum([res["recall"] for instance, res in predictions.items() if instance in trace_ids]) / len([instance for instance in predictions if instance in trace_ids])}')

# ### Check function connecting
# import networkx as nx
# # from swe_bench_rabbit.eval import make_graph
# from extract import clean_call_path

def eval_connect(graph, view_sequence, gold_dict):
    start_fn_found = False
    end_fn_found = False
    start_fn_node = ""
    end_fn_node = ""
    for node in view_sequence:
        if check_contain(file_line_range=node, file_line=gold_dict["start_lineno"]) and not start_fn_found:
            start_fn_found = True
            start_fn_node = node
        if check_contain(file_line_range=node, file_line=gold_dict["end_lineno"]) and not end_fn_found:
            end_fn_found = True
            end_fn_node = node
    print("=======")
    print("\n", view_sequence)
    print("\n", start_fn_found)
    print("\n", end_fn_found)
    if start_fn_found and end_fn_found:
        print("\n", nx.has_path(graph, start_fn_node, end_fn_node))
    return start_fn_found and end_fn_found and nx.has_path(graph, start_fn_node, end_fn_node)

def check_for_edge(calls_in_one, defs_in_one, defs_in_other, i, j):
    common_functions = calls_in_one.intersection(defs_in_other)
    if i == j:
        return len(common_functions) > 0
    else:
        common_functions = common_functions.difference(defs_in_one)
        return len(common_functions) > 0

def make_graph(view_sequence, view_dictionary, tolerance=2):
    # TODO: Alternative to full graph is look for a view that contains target at end and if found
    # see if can draw any edges ignoring tolerance
    G = nx.DiGraph()
    n = len(view_sequence)

    # Add nodes for each code block (using their index as identifier)
    G.add_nodes_from(view_sequence)
    # Iterate through pairs of blocks (v, u) where u comes after v
    for i, view_one in enumerate(view_sequence):  # Index of the potential calling block (earlier)
        calls_in_v = set(view_dictionary[view_one].get('calls', []))
        defs_in_v = set(view_dictionary[view_one].get('dfns', []))
        # Use sets for efficient intersection checking
        for j, view_two in enumerate(view_sequence):
            calls_in_u = set(view_dictionary[view_two].get('calls', []))
            defs_in_u = set(view_dictionary[view_two].get('dfns', []))
            if check_for_edge(calls_in_v, defs_in_v, defs_in_u, i, j):
                G.add_edge(view_one, view_two)
            if i != j:
                # No need to check both ways if they are same index
                if check_for_edge(calls_in_u, defs_in_u, defs_in_v, i, j):
                    G.add_edge(view_two, view_one)
    return G

def found_connect(view_dictionary, gold_path):
    viewed_defs = set()
    for v in view_dictionary.values():
        viewed_defs.update(v["dfns"])
    for call in clean_call_path(gold_path):
        if call.split("::")[-1].split(".")[-1] not in viewed_defs:
            return False
    return True

def main_connect():
    args = get_args()
    subfolders = sorted(os.listdir(args.directory))
    predictions = {}
    for instance_id in subfolders:
        print(instance_id)
        traj_path = os.path.join(args.directory, instance_id, f"{instance_id}.traj")
        if not os.path.isfile(traj_path):
            continue
        label_path = os.path.join(args.labels, f"{instance_id}.json")
        if not os.path.isfile(label_path):
            continue
        with open(label_path, "r") as f:
            labels = json.load(f)
            gold_dict = labels[0]
        formatted_steps = parse_trajectory(traj_path)
        view_sequence, view_dictionary = get_view_sequence(formatted_steps)
        graph = make_graph(view_sequence, view_dictionary)
        # Count as found if 1) any path was found or 2) the ground truth path can be validated as all appearing in views
        found = eval_connect(graph, view_sequence, gold_dict) 
        for i in range(len(labels)):
            if labels[i]["start"] == gold_dict["start"] and labels[i]["end"] == gold_dict["end"]:
                found = found or found_connect(view_dictionary, labels[i]["path"]) # TODO: Go through all paths for same fn set
        predictions[instance_id] = found
        if predictions[instance_id] != 1:
            print(instance_id)
    print(sum([v for k, v in predictions.items()]) / len(predictions))

### Check finding target function
def check_trajectory(traj_path, gold_answer):
    formatted_steps = parse_trajectory(traj_path)
    try:
        print("\t", gold_answer)
        print("\t", formatted_steps[-2]["response"])
        print("\t", gold_answer.split("::")[-1].split(".")[-1] in formatted_steps[-2]["response"])
        return gold_answer.split("::")[-1].split(".")[-1] in formatted_steps[-2]["response"]
    except IndexError:
        return None

def verify(client, gold, traj_path):
    formatted_steps = parse_trajectory(traj_path)
    if len(formatted_steps) < 2:
        return None
    response = ""
    for i in range(len(formatted_steps)-1, -1, -1):
        cur_response = re.findall(r"<think>(.*?)</think>", formatted_steps[i]["response"], re.DOTALL)
        if len(cur_response) > 0 and cur_response[0].strip() != "":
            response = cur_response[0]
            break
    print("\t", response)
    message = client.messages.create(
        model="claude-3-7-sonnet-20250219",
        temperature=0.0,
        max_tokens=2048,
        system="You are an assistant.",
        messages=[
                    {
                        "role": "user",
                        "content": [
                            {
                                "type": "text",
                                "text": f"A model was asked to find the name of a function in a repository given its description. Your task is to grade whether an LLM identified the right code function. The correct answer is {gold}. The response was {response}. Respond with yes or no only."
                            }
                        ]
                    }
                ]
    )  
    output = message.content[0].text
    # print(response, gold, output)
    return "yes" in output.lower()
    
    return gold.split("::")[-1].split(".")[-1] in response

def main_find():
    """
    args.directory is trajectories
    args.labels is swe_bench_paths/data/connect
    """
    args = get_args()
    subfolders = sorted(os.listdir(args.directory))
    client = anthropic.Anthropic()
    predictions = {}
    for instance_id in subfolders:
        print(instance_id, "===================")

        ### Changes
        # traj_path = os.path.join(args.directory, instance_id, f"{instance_id}_traj.md")
        # if not os.path.isfile(traj_path):
        #     continue
        traj_path = os.path.join(args.directory, instance_id, f"{instance_id}.traj")
        if not os.path.isfile(traj_path):
            continue
        ### Changes

        label_path = os.path.join(args.labels, f"{instance_id}.json")
        if not os.path.isfile(label_path):
            continue
        with open(label_path, "r") as f:
            labels = json.load(f)
            gold_answer = labels[0]["end"]
        # Eval
        result = {"formatted": False, "solved": False}

        ### Changes
        # with open(traj_path, "r") as f:
        #     output = f.read()
        #     response = re.findall(r"<output>(.*?)</output>", output, re.DOTALL)
        #     if len(response) > 0:
        #         response[0] = response[0].strip()
        #         result["formatted"] = True
        #         if gold_answer.endswith(response[0]):
        #             result["solved"] = 1
        #         else:
        #             print(f"\tWrong: {instance_id} for {gold_answer} and {response[0]}")
        #     else:
        #         print(f"\tBad format: {instance_id}, running string comparison anywhere in second-to-last message")
        # Previously this was in the else
        result["solved"] = verify(client, gold_answer, os.path.join(args.directory, instance_id, f"{instance_id}.traj")) # check_trajectory(os.path.join(args.directory, instance_id, f"{instance_id}.traj"), gold_answer)
        if not result["solved"]:
            print(f"\tWrong: {instance_id}, verify failed")
        else:
            print(f"\tCorrect")
        if result["solved"] is None:
            print("\tError in trajectory:", instance_id)
            continue # Do not save then
        ### Changes

        predictions[instance_id] = result
    print(f'Solved: {sum([v["solved"] for k, v in predictions.items()])} / {len(predictions)}')
    print(f'Format: {sum([v["formatted"] for k, v in predictions.items()])} / {len(predictions)}')
    # print(f'')

### Based on hunk count
def get_hunk_args():
    parser = argparse.ArgumentParser()
    # To extract edited lines in ground truth patches for each instance
    parser.add_argument('-f', '--hunk_counts', default="verified_hunk_counts.jsonl")
    parser.add_argument('-r', '--report')
    parser.add_argument('-n', '--number', type=int, default=1)
    return parser.parse_args()

def main_eval_hunk_limit():
    args = get_hunk_args()
    with open(args.hunk_counts, "r") as f:
        hunk_counts = json.load(f)
    with open(args.report, 'r') as f:
        report = json.load(f)
    total = 0
    submitted = len(report["submitted_ids"])
    resolved = 0
    for instance_id in report["submitted_ids"]:
        if hunk_counts[instance_id] <= args.number:
            total += 1
            if instance_id in report["resolved_ids"]:
                resolved += 1
    print(args.report, "=====")
    print("Total:", f"{resolved}/500")
    print("Submitted:", f"{resolved}/{submitted}")
    print("Hunk Count:", f"{resolved}/{total}")

if __name__ == "__main__":
    # main_locate_path()
    # main_find()
    main_patch_recall()
    # main_eval_hunk_limit()