#!/usr/bin/env python3
"""
A script to parse SWE-agent trajectory files (.traj) and format them in a readable way.
Also retrieves ground truth data from SWE-bench_Lite for the instance.
"""

import argparse
import json
import os
import sys
from typing import Dict, Any, List, Optional
import re
from pathlib import Path

try:
    from datasets import load_dataset
    HF_AVAILABLE = True
except ImportError:
    HF_AVAILABLE = False
    print("Warning: Hugging Face datasets library not available. Ground truth data won't be displayed.")
    print("Install with: pip install datasets")

def format_observation(observation: str) -> str:
    """Format observation to make it more readable."""
    # Handle file content observations
    if observation.startswith("[File:") and "] lines total)" in observation:
        header_match = re.match(r'\[File: (.*?) \((\d+) lines total\)\]', observation)
        if header_match:
            file_path, line_count = header_match.groups()
            content = observation[header_match.end():]
            formatted = f"FILE: {file_path} ({line_count} lines)\n"
            
            # Format the content with line numbers
            lines = content.split('\n')
            for line in lines:
                if re.match(r'^\d+:', line):
                    # Line already has a number prefix
                    formatted += f"  {line}\n"
                else:
                    formatted += f"  {line}\n"
            
            return formatted.rstrip()
    
    # Handle error traces
    if "Traceback (most recent call last):" in observation:
        return "ERROR:\n  " + observation.replace("\n", "\n  ")
    
    # Handle command outputs
    return observation

def extract_execution_time(trajectory_step: Dict[str, Any]) -> Optional[float]:
    """Extract execution time from trajectory step if available."""
    if "metrics" in trajectory_step and "execution_time" in trajectory_step["metrics"]:
        return trajectory_step["metrics"]["execution_time"]
    return None

def parse_trajectory(traj_path: str) -> List[Dict[str, Any]]:
    """Parse trajectory file and extract key information."""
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
            "observation": format_observation(step.get("observation", "")),
            "response": step.get("response", ""),
            "execution_time": extract_execution_time(step)
        }
        
        # Only include steps that have at least an action or response
        if formatted_step["action"] or formatted_step["response"]:
            formatted_steps.append(formatted_step)
    
    return formatted_steps

def get_instance_id_from_path(traj_path: str) -> str:
    """Extract instance_id from trajectory path."""
    # Get the directory containing the .traj file
    dir_path = os.path.dirname(traj_path)
    folder_name = os.path.basename(dir_path)
    
    # For paths like gpt4__swe-bench-dev-easy_first_only__default__t-0.00__p-0.95__c-3.00__install-1/pydicom__pydicom-1458.traj
    # get the filename without extension as the instance_id
    traj_filename = os.path.basename(traj_path)
    instance_id = os.path.splitext(traj_filename)[0]
    
    return instance_id

def get_ground_truth(ds, instance_id: str) -> Dict[str, Any]:
    """Retrieve ground truth data from SWE-bench_Lite for the instance."""
    if not HF_AVAILABLE:
        return {"error": "Hugging Face datasets library not available"}
    
    try:        
        # Find the data for the specific instance_id
        for i in ds:
            if i["instance_id"] == instance_id:
                instance_data = i
                print(i.get("instance_id"))
                break
        
        if instance_data:
            # Extract relevant information
            return {
                "instance_id": instance_data["instance_id"],
                "problem_statement": instance_data["problem_statement"],
                "base_commit": instance_data.get("base_commit", ""),
                "patch": instance_data.get("patch", ""),
                "FAIL_TO_PASS": instance_data.get("FAIL_TO_PASS", []),
                "PASS_TO_PASS": instance_data.get("PASS_TO_PASS", [])
            }
        else:
            return {"error": f"No ground truth data found for instance_id: {instance_id}"}
    except Exception as e:
        return {"error": f"Error retrieving ground truth data: {str(e)}"}

def write_formatted_trajectory(formatted_steps: List[Dict[str, Any]], output_path: str, ground_truth: Dict[str, Any]) -> None:
    """Write formatted trajectory to output file."""
    with open(output_path, 'w') as f:
        f.write("# TRAJECTORY ANALYSIS\n\n")

        
        if "error" in ground_truth:
            f.write(f"Error: {ground_truth['error']}\n")
        else:
            f.write(f"## Instance ID: {ground_truth['instance_id']}\n\n")
            
            f.write("## Problem Statement\n")
            f.write("```\n")
            f.write(ground_truth['problem_statement'])
            f.write("\n```\n\n")
            
            # if ground_truth.get('base_commit'):
            #     f.write(f"## Base Commit: {ground_truth['base_commit']}\n\n")

        for i, step in enumerate(formatted_steps, 1):
            f.write(f"## STEP {i}\n\n")
            
            if step["response"]:
                f.write("### RESPONSE\n")
                f.write("```\n")
                f.write(step["response"])
                f.write("\n```\n\n")
            
            if step["action"]:
                f.write("### ACTION\n")
                f.write("```\n")
                f.write(step["action"])
                f.write("\n```\n\n")
            
            if step["observation"]:
                f.write("### OBSERVATION\n")
                f.write("```\n")
                f.write(step["observation"])
                f.write("\n```\n\n")
            
            if step["execution_time"] is not None:
                f.write(f"### EXECUTION TIME\n")
                f.write(f"{step['execution_time']:.2f} seconds\n\n")
            
            f.write("---\n\n")
        
        # Ground truth data
        f.write("# GROUND TRUTH DATA\n\n")
        
        if "error" in ground_truth:
            f.write(f"Error: {ground_truth['error']}\n")
        else:
            # f.write(f"## Instance ID: {ground_truth['instance_id']}\n\n")
            
            # f.write("## Problem Statement\n")
            # f.write("```\n")
            # f.write(ground_truth['problem_statement'])
            # f.write("\n```\n\n")
            
            # if ground_truth.get('base_commit'):
            #     f.write(f"## Base Commit: {ground_truth['base_commit']}\n\n")
            
            if ground_truth.get('patch'):
                f.write("## Patch\n")
                f.write("```diff\n")
                f.write(ground_truth['patch'])
                f.write("\n```\n\n")
            
            # if ground_truth.get('FAIL_TO_PASS'):
            #     f.write("## Tests (FAIL → PASS)\n")
            #     for test in ground_truth['FAIL_TO_PASS']:
            #         f.write(f"- {test}\n")
            #     f.write("\n")
            
            # if ground_truth.get('PASS_TO_PASS'):
            #     f.write("## Tests (PASS → PASS)\n")
            #     for test in ground_truth['PASS_TO_PASS']:
            #         f.write(f"- {test}\n")
            #     f.write("\n")

def main() -> None:
    """Main function to parse arguments and process trajectory file."""
    parser = argparse.ArgumentParser(description="Parse and format SWE-agent trajectory files.")
    parser.add_argument("traj_path", help="Path to the .traj file")
    parser.add_argument("--output", "-o", help="Output file path (default: <traj_path>.md)")
    parser.add_argument("--skip-ground-truth", action="store_true", help="Skip retrieving ground truth data")
    
    args = parser.parse_args()

    
    if not os.path.exists(args.traj_path):
        print(f"Error: Trajectory file not found: {args.traj_path}")
        sys.exit(1)
    
    if not args.output:
        args.output = f"{args.traj_path}.md"

    
    # Write formatted trajectory
    if not os.path.isfile(args.output):
        # Parse trajectory
        formatted_steps = parse_trajectory(args.traj_path)
        
        # Get ground truth data
        ground_truth = {}
        if not args.skip_ground_truth:
            ds = load_dataset("princeton-nlp/SWE-Bench_Lite", split="test")
            instance_id = get_instance_id_from_path(args.traj_path)
            ground_truth = get_ground_truth(ds, instance_id)

        write_formatted_trajectory(formatted_steps, args.output, ground_truth)
        print(f"Formatted trajectory written to: {args.output}")
    else:
        print(f"Trajectory already written at {args.output}")

if __name__ == "__main__":
    main()