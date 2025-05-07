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
import statistics
from typing import Dict, Any, List

def get_args():
    parser = argparse.ArgumentParser()
    parser.add_argument('-d', '--directory')
    parser.add_argument('-r', '--report')
    parser.add_argument('-o','--output', help='output file name', default="output.jsonl")
    return parser.parse_args()

### COPIED FROM SWE_BENCH_TRACES
def clean_ground_truth_calls(label):
    ground_truth_calls = label["code"].strip().split("\n")
    if "" in ground_truth_calls:
        ground_truth_calls.remove("")
    for i in range(len(ground_truth_calls)-1, -1, -1):
        if "<" in ground_truth_calls[i] and ">" in ground_truth_calls[i]:
            ground_truth_calls.pop(i)
    return ground_truth_calls
###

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
    G.add_nodes_from(view_sequence)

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
            defs_in_v = set(view_dictionary[view].get('dfns', []))

            # Find functions defined in u that were called in v
            common_functions = calls_in_v.intersection(defs_in_u)
            # Remove difference because often see that model will
            # 1. Repeat view on same span and say it found call
            # 2. See another view with __new__ or rotate() and say thats the call when it was self.rotate
            common_functions = common_functions.difference(defs_in_v)
            if common_functions:
                # Add a directed edge from the calling block
                # to the defining block
                G.add_edge(view, target_view)
                # print(view, target_view, common_functions)
    return G

def find_longest_path_dfs(graph, start_node=None):
    """
    Calculates the maximum depth (length of the longest simple path found by DFS,
    measured in edges) and the corresponding path in a graph starting from a
    specific node using DFS.

    Note: For general graphs, the longest path problem is NP-hard. This DFS approach
    finds the longest path encountered *within the specific traversal path* of the DFS
    starting from start_node. It does not guarantee finding the absolute longest
    simple path in the entire graph if the graph is complex or has cycles not
    fully explored by the initial DFS path. It works well for trees and DAGs starting
    from a source.

    Args:
        graph: A NetworkX graph object (DiGraph or Graph).
        start_node: The starting node for DFS. If None, it starts from an
                    arbitrary node present in the graph.

    Returns:
        A tuple: (max_depth, longest_path_list).
        max_depth is the number of edges in the longest path found.
        longest_path_list is a list of nodes in that path.
        Returns (0, []) if the graph is empty or has no nodes.
        Returns (0, [start_node]) if the start node exists but has no outgoing
        paths within its connected component (relative to the DFS).
    """
    if not graph or not graph.nodes:
        return 0, []

    # Ensure start_node exists or pick one if None
    if start_node is None:
        # Handles the case where graph is not empty but has no nodes explicitly
        if not graph.nodes:
             return 0, []
        start_node = next(iter(graph)) # Pick an arbitrary node
    elif start_node not in graph:
         raise ValueError(f"Start node {start_node} not in graph")

    visited = set() # Keep track of visited nodes for the entire DFS run

    def dfs_recursive(node):
        """
        Performs DFS from 'node', returning the max depth (edges) and path
        found starting *from* this node.

        Returns:
            A tuple: (depth_from_node, path_from_node)
            depth_from_node: Number of edges in the longest path starting *from* this node.
            path_from_node: List of nodes in that longest path, starting *with* this node.
        """
        visited.add(node) # Mark node as visited for this DFS traversal

        max_depth_found = 0        # Max depth (edges) found starting from any neighbor
        best_path_tail = []        # Path segment *after* current node achieving that max depth

        # Explore neighbors
        for neighbor in graph.neighbors(node):
            if neighbor not in visited:
                # Recursively find the longest path starting from the neighbor
                # neighbor_path starts *with* the neighbor node
                (neighbor_depth, neighbor_path) = dfs_recursive(neighbor)

                # Calculate the depth if we go through this neighbor
                # It's 1 (for edge node->neighbor) + depth found from neighbor
                current_path_depth = 1 + neighbor_depth

                # Check if the path through this neighbor is the longest found so far
                if current_path_depth > max_depth_found:
                    max_depth_found = current_path_depth
                    # The best path *tail* starts at the neighbor, so store the neighbor's path
                    best_path_tail = neighbor_path

        # --- Backtracking ---
        # In this specific algorithm aiming for the longest simple path starting from
        # the original start_node, we keep nodes marked as visited globally for
        # the entire run to prevent cycles within the overall search.
        # If we needed to explore all possible simple paths (more complex),
        # we might remove the node from visited here upon returning.
        # visited.remove(node) # Keep commented out

        # Construct the full path starting from the current node by prepending it
        full_path_from_node = [node] + best_path_tail

        # Return the depth found (number of edges starting from here) and the path list
        return max_depth_found, full_path_from_node

    # Initial call to the recursive function starting from the specified node
    max_depth_result, longest_path_result = dfs_recursive(start_node)

    return max_depth_result, longest_path_result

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

def main() -> None:
    args = get_args()
    # view_dataset(labels)
    ### Skip files that contain traces (go backwards)
    skip_ids = set()
    # with open("../swe_bench_traces/labels.jsonl", "r") as f:
    #     labels = [json.loads(line) for line in f.readlines()]
    #     for label in labels:
    #         ground_truth_calls = clean_ground_truth_calls(label)
    #         if len(ground_truth_calls) != 0:
    #             skip_ids.add(label["id"])
    #     print("Skipping", len(skip_ids))
    ### Start iterating through files and evaluating
    with open(args.report, "r") as f:
        report = json.load(f)
    subfolders = sorted(os.listdir(args.directory))
    edge_counts = {}
    ### Get dictionary of model's explored files for every instance
    for instance_id in subfolders:
        if instance_id in skip_ids:
            continue
        # instance_id = "sympy__sympy-15346" # 21614, 13146
        # print()
        traj_path = os.path.join(args.directory, instance_id, f"{instance_id}.traj")
        if not os.path.isfile(traj_path):
            continue
        # Parse trajectory
        formatted_steps = parse_trajectory(traj_path)
        # Get exploratiocd n results
        view_sequence, view_dictionary = get_view_sequence(formatted_steps)
        # print(f'====\n{view_sequence}')
        graph = make_graph(view_sequence, view_dictionary)
        # print(graph.edges)
        md = 0
        max_path = []
        avg_depth = {}
        for node in view_sequence:
            if graph.in_degree(node) == 0:
                depth, path = find_longest_path_dfs(graph, node)
                if depth >= 0:
                    avg_depth[node] = depth
                if depth > md:
                    md = depth
                    max_path = path
        try:
            # print(instance_id)
            # print(md, max_path)
            edge_counts[instance_id] = {"max_depth": md, 
                                        "avg_depth": sum(avg_depth.values()) / len(avg_depth), 
                                        "n_start_nodes": len(avg_depth),
                                        "total_edges": len(graph.edges), 
                                        "solved": instance_id in report["resolved_ids"],
                                        "avg_depth_full": avg_depth}
            # print("======")
        except ZeroDivisionError:
            print("ruh roh")
            continue
        with open(args.output, "w") as f:
            json.dump(edge_counts, f)
        # break
    # for k in edge_counts:
    #     print(f'{k}: {edge_counts[k]}, {k in report["resolved_ids"]}')
    print(len(edge_counts))
    print("Accuracy:", len([i for i in edge_counts if i in report["resolved_ids"]]) / len(edge_counts))
    print("Max Depth:")
    print("\tNET AVG", sum(edge_counts[k]["max_depth"] for k in edge_counts) / len(edge_counts))
    print("\tRESOLVED AVG:", sum(edge_counts[k]["max_depth"] for k in edge_counts if k in report["resolved_ids"]) / len([k for k in edge_counts if k in report["resolved_ids"]]))
    print("\tUNRESOLVED AVG", sum(edge_counts[k]["max_depth"] for k in edge_counts if k in report["unresolved_ids"]) / len([k for k in edge_counts if k in report["unresolved_ids"]]))
    print("\tNET MEDIAN", statistics.median([edge_counts[k]["max_depth"] for k in edge_counts]))
    print("\tNET STD", statistics.stdev([edge_counts[k]["max_depth"] for k in edge_counts]))
    print("\tRESOLVED MEDIAN", statistics.median([edge_counts[k]["max_depth"] for k in edge_counts if k in report["resolved_ids"]]))
    print("\tUNRESOLVED MEDIAN", statistics.median([edge_counts[k]["max_depth"] for k in edge_counts if k in report["unresolved_ids"]]))
    print("Avg Depth:")
    print("\tNET AVG", sum(edge_counts[k]["avg_depth"] for k in edge_counts) / len(edge_counts))
    print("\tRESOLVED AVG:", sum(edge_counts[k]["avg_depth"] for k in edge_counts if k in report["resolved_ids"]) / len([k for k in edge_counts if k in report["resolved_ids"]]))
    print("\tUNRESOLVED AVG", sum(edge_counts[k]["avg_depth"] for k in edge_counts if k in report["unresolved_ids"]) / len([k for k in edge_counts if k in report["unresolved_ids"]]))
    print("\tNET MEDIAN", statistics.median([edge_counts[k]["avg_depth"] for k in edge_counts]))
    print("\tNET STD", statistics.stdev([edge_counts[k]["avg_depth"] for k in edge_counts]))
    print("\tRESOLVED MEDIAN", statistics.median([edge_counts[k]["avg_depth"] for k in edge_counts if k in report["resolved_ids"]]))
    print("\tUNRESOLVED MEDIAN", statistics.median([edge_counts[k]["avg_depth"] for k in edge_counts if k in report["unresolved_ids"]]))
    print("Total Edges:")
    print("\tNET AVG", sum(edge_counts[k]["total_edges"] for k in edge_counts) / len(edge_counts))
    print("\tRESOLVED AVG:", sum(edge_counts[k]["total_edges"] for k in edge_counts if k in report["resolved_ids"]) / len([k for k in edge_counts if k in report["resolved_ids"]]))
    print("\tUNRESOLVED AVG", sum(edge_counts[k]["total_edges"] for k in edge_counts if k in report["unresolved_ids"]) / len([k for k in edge_counts if k in report["unresolved_ids"]]))
    print("\tNET MEDIAN", statistics.median([edge_counts[k]["total_edges"] for k in edge_counts]))
    print("\tNET STD", statistics.stdev([edge_counts[k]["total_edges"] for k in edge_counts]))
    print("\tRESOLVED MEDIAN", statistics.median([edge_counts[k]["total_edges"] for k in edge_counts if k in report["resolved_ids"]]))
    print("\tUNRESOLVED MEDIAN", statistics.median([edge_counts[k]["total_edges"] for k in edge_counts if k in report["unresolved_ids"]]))
    print("Total Start Nodes:")
    print("\tNET AVG", sum(edge_counts[k]["n_start_nodes"] for k in edge_counts) / len(edge_counts))
    # print("\tRESOLVED AVG:", sum(edge_counts[k]["total_edges"] for k in edge_counts if k in report["resolved_ids"]) / len([k for k in edge_counts if k in report["resolved_ids"]]))
    # print("\tUNRESOLVED AVG", sum(edge_counts[k]["total_edges"] for k in edge_counts if k in report["unresolved_ids"]) / len([k for k in edge_counts if k in report["unresolved_ids"]]))


    ### Evaluate

if __name__ == "__main__":
    main()