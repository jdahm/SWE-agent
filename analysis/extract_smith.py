#!/usr/bin/env python3
"""
Extract trajectories from SWE-Smith JSON files and save them in a readable format.
"""

import argparse
import json
import os
from pathlib import Path
import sys

def extract_trajectory(file_path):
    """Extract trajectory data from a SWE-Smith JSON file."""
    with open(file_path, 'r') as f:
        data = json.load(f)
    
    if "messages" in data:
        # SWE-Smith format with messages
        return data["messages"]
    elif "trajectory" in data:
        # Old format with trajectory field
        return data["trajectory"]
    elif "history" in data:
        # Alternative format with history field
        return data["history"]
    else:
        print(f"Warning: No trajectory data found in {file_path}")
        return []

def format_trajectory(trajectory, output_file):
    """Format and write trajectory to output file."""
    with open(output_file, 'w') as f:
        f.write("# TRAJECTORY\n\n")
        
        for i, step in enumerate(trajectory, 1):
            f.write(f"## STEP {i}\n\n")
            
            # Extract role (if available)
            if "role" in step:
                role = step["role"].upper()
                f.write(f"### {role}\n")
            
            # Extract content (primary field for messages)
            if "content" in step:
                f.write("```\n")
                f.write(step["content"])
                f.write("\n```\n\n")
            
            # Support for older trajectory format fields
            if "response" in step:
                f.write("### RESPONSE\n")
                f.write("```\n")
                f.write(step["response"])
                f.write("\n```\n\n")
            
            if "action" in step:
                f.write("### ACTION\n")
                f.write("```\n")
                f.write(step["action"])
                f.write("\n```\n\n")
            
            if "observation" in step:
                f.write("### OBSERVATION\n")
                f.write("```\n")
                f.write(step["observation"])
                f.write("\n```\n\n")
            
            if "metrics" in step and "execution_time" in step["metrics"]:
                f.write(f"### EXECUTION TIME\n")
                f.write(f"{step['metrics']['execution_time']:.2f} seconds\n\n")
            
            f.write("---\n\n")

def main():
    parser = argparse.ArgumentParser(description="Extract trajectory from SWE-Smith JSON files")
    parser.add_argument("input_file", help="Path to the SWE-Smith JSON file")
    parser.add_argument("--output", "-o", help="Output file path (default: <input_file>.md)")
    
    args = parser.parse_args()
    
    if not os.path.exists(args.input_file):
        print(f"Error: Input file not found: {args.input_file}")
        sys.exit(1)
    
    if not args.output:
        args.output = f"{args.input_file}.md"
    
    # Extract and format trajectory
    trajectory = extract_trajectory(args.input_file)
    format_trajectory(trajectory, args.output)
    print(f"Trajectory extracted and saved to: {args.output}")

if __name__ == "__main__":
    main()