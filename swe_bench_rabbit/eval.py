#!/usr/bin/env python3
"""
A script to parse SWE-agent trajectory files (.traj) and format them in a readable way.
Also retrieves ground truth data from SWE-bench_Lite for the instance.
"""

import argparse
import json
import networkx as nx
import os
import re
from typing import Dict, Any, List

def get_args():
    parser = argparse.ArgumentParser()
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

def make_graph(view_sequence, view_dictionary, tolerance=2):
    G = nx.DiGraph()
    n = len(view_sequence)

    # Add nodes for each code block (using their index as identifier)
    G.add_nodes_from(range(n))

    # Iterate through pairs of blocks (v, u) where u comes after v
    for i, view in enumerate(view_sequence):  # Index of the potential calling block (earlier)
        # Use sets for efficient intersection checking
        calls_in_v = set(view_dictionary[view].get('calls', []))

        # If block 'v' calls no functions, it cannot be the target of any edge
        if not calls_in_v:
            continue

        for u in range(i + 1, min(i + 1 + tolerance, n)): # Index of the potential defining block (later)
            target_view = view_sequence[u]
            defs_in_u = set(view_dictionary[target_view].get('dfns', []))

            # Find functions defined in u that were called in v
            common_functions = calls_in_v.intersection(defs_in_u)

            if common_functions:
                # Add a directed edge from the calling block
                # to the defining block
                G.add_edge(view, target_view)
    return G

def direct_rabbit(view_sequence, tolerance=2):
    prev_calls = []
    # If in last 3 calls, then add this call in and pop
    # But could do pos 2 and 3 are both extend of 1 but not off each other so should be len 2 each not len 3
    # So make graph, and then use tolerance to calc max depth

def indirect_rabbit(view_sequence):
    prev_calls = ()

def max_depth(graph, start_node=None):
    """
    Calculates the maximum depth of a graph using DFS.

    Args:
        graph: A NetworkX graph object.
        start_node: The starting node for DFS. If None, it starts from the first node in the graph.

    Returns:
        The maximum depth of the graph.
    """
    if not graph:
        return 0
    
    if start_node is None:
        start_node = next(iter(graph))

    max_d = []
    visited = set()

    def dfs_depth(node, depth):
        visited.add(node)
        max_depth_from_here = depth
        for neighbor in graph.neighbors(node):
            if neighbor not in visited:
                max_depth_from_here = max(max_depth_from_here, dfs_depth(neighbor, depth + 1))
        return max_depth_from_here

    return dfs_depth(start_node, 0)

def parse_observation(observation):
    dfns = set()
    calls = set()
    def_pattern = r"\s*(?:(?:async\s+)?def|class)\s+([a-zA-Z_][a-zA-Z0-9_]*)\(" # All class, fn, definitions
    fn_call_pattern = r"(?<!\bdef\s)(?<!\bclass\s)([a-zA-Z_][a-zA-Z0-9_]*)\(" # All class, fn calls
    fn_call_pattern_v2 = r"(?<!\bdef\s_)(?<!\bclass\s_)([a-zA-Z_][a-zA-Z0-9_]*)\(" # All class, fn calls
    dfns.update(re.findall(def_pattern, observation, re.MULTILINE))
    calls.update(set(re.findall(fn_call_pattern, observation)) & set(re.findall(fn_call_pattern_v2, observation)))
    if '__init__' in dfns:
        dfns.remove('__init__')
    return dfns, calls

def main() -> None:
    args = get_args()
    with open(args.report, "r") as f:
        report = json.load(f)
    # view_dataset(labels)
    subfolders = sorted(os.listdir(args.directory))
    edge_counts = {}
    ### Get dictionary of model's explored files for every instance
    for instance_id in subfolders:
        # instance_id = "sympy__sympy-13146" # 21614, 13146
        # print()
        traj_path = os.path.join(args.directory, instance_id, f"{instance_id}.traj")
        if not os.path.isfile(traj_path):
            continue
        # Parse trajectory
        formatted_steps = parse_trajectory(traj_path)
        # Get exploration results
        view_sequence, view_dictionary = get_view_sequence(formatted_steps)
        # print(f'====\n{view_sequence}')
        graph = make_graph(view_sequence, view_dictionary)
        # print(graph.edges)
        md = 0
        avg_depth = []
        for node in graph.nodes:
            depth = max_depth(graph, node)
            avg_depth.append(depth)
            if depth > md:
                md = depth
        edge_counts[instance_id] = {"max_depth": md, "avg_depth": sum(avg_depth) / len(avg_depth), "total_edges": len(graph.edges)}
        # break

    for k in edge_counts:
        print(f'{k}: {edge_counts[k]}, {k in report["resolved_ids"]}')
    print("Max Depth:")
    print("NET AVG", sum(edge_counts[k]["max_depth"] for k in edge_counts) / len(edge_counts))
    print(sum(edge_counts[k]["max_depth"] for k in edge_counts if k in report["resolved_ids"]) / len(edge_counts[k]["max_depth"] for k in edge_counts if k in report["resolved_ids"]))
    print(sum(edge_counts[k]["max_depth"] for k in edge_counts if k not in report["resolved_ids"]) / len(edge_counts[k]["max_depth"] for k in edge_counts if k not in report["resolved_ids"]))
    print("Avg Depth:")
    print("NET AVG", sum(edge_counts[k]["avg_depth"] for k in edge_counts) / len(edge_counts))
    print(sum(edge_counts[k]["avg_depth"] for k in edge_counts if k in report["resolved_ids"]) / len(edge_counts[k]["avg_depth"] for k in edge_counts if k in report["resolved_ids"]))
    print(sum(edge_counts[k]["avg_depth"] for k in edge_counts if k not in report["resolved_ids"]) / len(edge_counts[k]["avg_depth"] for k in edge_counts if k in report["resolved_ids"]))
    print("Total Edges:")
    print("NET AVG", sum(edge_counts[k]["total_edges"] for k in edge_counts) / len(edge_counts))
    print(sum(edge_counts[k]["total_edges"] for k in edge_counts if k in report["resolved_ids"]) / len(edge_counts[k]["total_edges"] for k in edge_counts if k in report["resolved_ids"]))
    print(sum(edge_counts[k]["total_edges"] for k in edge_counts if k not in report["resolved_ids"]) / len(edge_counts[k]["total_edges"] for k in edge_counts if k in report["resolved_ids"]))
    
    ### Evaluate

if __name__ == "__main__":
    main()