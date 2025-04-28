import argparse
import json
import os
import re

def get_args():
    parser = argparse.ArgumentParser()
    parser.add_argument('-p', '--patch_dir')
    parser.add_argument('-o', '--output', default='output.jsonl')
    return parser.parse_args()

def get_modified_lines(patch_path):
    lines_by_file = {}
    current_file = None
    current_line_number = None

    with open(patch_path) as f:
        for line in f:
            # Mark the current file
            if line.startswith('--- a/'):
                current_file = line.strip().split('--- a/')[-1]
                if current_file not in lines_by_file:
                    lines_by_file[current_file] = []
            # Mark start of hunk (reset line count)
            elif line.startswith('@@'):
                # Searches for +{start_line}, {number of lines in hunk}
                match = re.search(r'\-(\d+)(?:,(\d+))?', line)
                if match:
                    current_line_number = int(match.group(1))
                    number_lines = int(match.group(2))
                    lines_by_file[current_file].append([current_line_number, current_line_number + number_lines - 1])
    return lines_by_file

def main():
    args = get_args()
    subfolders = sorted(os.listdir(args.patch_dir))
    ### Get ground truth
    predictions = {}
    for filename in subfolders:
        instance_id, _ = os.path.splitext(filename)
        print(instance_id)
        lines_by_file = get_modified_lines(os.path.join(args.patch_dir, filename))
        predictions[instance_id] = lines_by_file
        print(f"\t{lines_by_file}")
    ### Save
    with open(args.output, "w") as f:
        json.dump(predictions, f)
    

if __name__ == "__main__":
    main()