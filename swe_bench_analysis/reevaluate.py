import argparse
import json
import re
import os
from typing import Dict, Any, List

def get_args():
    parser = argparse.ArgumentParser()
    parser.add_argument('-d','--directory', help='directory of generated trajectories using model')
    parser.add_argument('-r', '--report')
    parser.add_argument('-l', '--labels', help="directory of gold patches", default="../swe_bench_paths/data/patches")
    return parser.parse_args()

def get_removed_lines_with_line_numbers(patch):
    rm_lines_by_file = {}
    current_file = None
    current_line_number = None
    in_hunk = False

    for line in patch:
        # Mark the current file
        if line.startswith('--- a/'):
            current_file = line.strip().split('--- a/')[-1]
            if current_file not in rm_lines_by_file:
                rm_lines_by_file[current_file] = []
        # Mark start of hunk (reset line count)
        elif line.startswith('@@'):
            # Searches for +{start_line}, {number of lines in hunk}
            match = re.search(r'\-(\d+)(?:,(\d+))?', line)
            if match:
                current_line_number = int(match.group(1))
                in_hunk = True
        # Look for edited lines and mark them
        elif in_hunk:
            if line.startswith('-') and not line.startswith('---'):
                rm_lines_by_file[current_file].append((current_line_number, line[1:].rstrip()))
                current_line_number += 1
            elif line.startswith('+') and not line.startswith('+++'):
                # deletion line — doesn't affect current_line_number
                pass
            else:
                # context line: both old and new line numbers increment
                current_line_number += 1
    return rm_lines_by_file

def get_added_lines_with_line_numbers(patch):
    added_lines_by_file = {}
    current_file = None
    current_line_number = None
    in_hunk = False

    for line in patch:
        # Mark the current file
        if line.startswith('+++ b/'):
            current_file = line.strip().split('+++ b/')[-1]
            if current_file not in added_lines_by_file:
                added_lines_by_file[current_file] = []
        # Mark start of hunk (reset line count)
        elif line.startswith('@@'):
            # Searches for +{start_line}, {number of lines in hunk}
            match = re.search(r'\+(\d+)(?:,(\d+))?', line)
            if match:
                current_line_number = int(match.group(1))
                in_hunk = True
        # Look for edited lines and mark them
        elif in_hunk:
            if line.startswith('+') and not line.startswith('+++'):
                added_lines_by_file[current_file].append((current_line_number, line[1:].rstrip()))
                current_line_number += 1
            elif line.startswith('-') and not line.startswith('---'):
                # deletion line — doesn't affect current_line_number
                pass
            else:
                # context line: both old and new line numbers increment
                current_line_number += 1
    return added_lines_by_file

def main():
    args = get_args()
    with open(args.report, "r") as f:
        report = json.load(f)
    subfolders = sorted(os.listdir(args.directory))
    predictions = {}
    for instance_id in subfolders:
        print(instance_id)
        traj_path = os.path.join(args.directory, instance_id, f"{instance_id}_traj.md")
        if not os.path.isfile(traj_path):
            print("\tSkipping...")
            continue
        with open(traj_path, "r") as f:
            output = f.read()
            pred_patch = re.findall(r"### OBSERVATION\n```(.*?)```", output, re.DOTALL)
            actual_patch = re.findall(r"## Patch\n```diff\n(.*?)```", output, re.DOTALL)
        if len(pred_patch) == 0 or len(actual_patch) == 0:
            print("\t", "No patches found.")
            continue
        else:
            # print(pred_patch[-1])
            pred_patch = pred_patch[-1].split("\n")
            # print(actual_patch[0])
            actual_patch = actual_patch[0].split("\n")
            pred_add_lines, pred_rem_lines = get_added_lines_with_line_numbers(pred_patch), get_removed_lines_with_line_numbers(pred_patch)
            actual_add_lines, actual_rem_lines = get_added_lines_with_line_numbers(actual_patch), get_removed_lines_with_line_numbers(actual_patch)
        solved = instance_id in report["resolved_ids"]
        # print(solved)
        for filename in actual_rem_lines:
            if filename not in pred_rem_lines:
                solved = False
        # print(pred_rem_lines)
        # print(actual_rem_lines)
        # print(solved)
        pred_line_ct = sum([len(lines) for filename, lines in pred_add_lines.items()]) + sum([len(lines) for filename, lines in pred_rem_lines.items()])
        actual_line_ct = sum([len(lines) for filename, lines in actual_add_lines.items()]) + sum([len(lines) for filename, lines in actual_rem_lines.items()])
        # print(pred_line_ct, actual_line_ct)
        if actual_line_ct * 10 < pred_line_ct:
            solved = False
        predictions[instance_id] = solved
        # break
    print(f"{sum(predictions.values())} / {len(predictions)} = {sum(predictions.values()) / len(predictions)}")

main()