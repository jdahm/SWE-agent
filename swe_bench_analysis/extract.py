import argparse
import copy
import json
import os
import re

from datasets import load_dataset

def get_args():
    parser = argparse.ArgumentParser()
    # To extract edited lines in ground truth patches for each instance
    parser.add_argument('-p', '--patch_dir')
    parser.add_argument('-of', '--output_file', default='verified_patch_line_ranges.jsonl')

    # To extract pairs of functions to find paths between
    parser.add_argument('-l', '--label_dir', default='../swe_bench_paths/data/labelled_calls_fixed/')
    parser.add_argument('-o', '--output_dir', default='../swe_bench_paths/data/connect/')
    parser.add_argument('-m', '--max_len', type=int, default=10)

    # To convert function descriptions into questions
    parser.add_argument('-c', '--config', default="config.yaml")
    parser.add_argument('-d', '--directory')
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

def main_patch_lines():
    args = get_args()
    subfolders = sorted(os.listdir(args.patch_dir))
    # Get ground truth
    predictions = {}
    for filename in subfolders:
        instance_id, _ = os.path.splitext(filename)
        print(instance_id)
        lines_by_file = get_modified_lines(os.path.join(args.patch_dir, filename))
        predictions[instance_id] = lines_by_file
        print(f"\t{lines_by_file}")
    # Save
    with open(args.output_file, "w") as f:
        json.dump(predictions, f)

### For getting number of changed fns (roughly) per patch
def get_hunk_args():
    parser = argparse.ArgumentParser()
    # To extract edited lines in ground truth patches for each instance
    parser.add_argument('-p', '--patch_dir')
    parser.add_argument('-o', '--output')
    parser.add_argument('-r', "--report")
    return parser.parse_args()

def get_hunk_count(patch_path):
    hunk_count = 0
    if patch_path.endswith(".patch"):
        with open(patch_path) as f:
            for line in f:
                # Mark start of hunk (reset line count)
                if line.startswith('@@'):
                    # Searches for +{start_line}, {number of lines in hunk}
                    match = re.search(r'\-(\d+)(?:,(\d+))?', line)
                    if match:
                        hunk_count += 1
    elif patch_path.endswith(".pred"):
        with open(patch_path) as f:
            text = json.load(f)["model_patch"]
            if text is None:
                return 0
            for line in text.splitlines():
                # Mark start of hunk (reset line count)
                if line.startswith('@@'):
                    # Searches for +{start_line}, {number of lines in hunk}
                    match = re.search(r'\-(\d+)(?:,(\d+))?', line)
                    if match:
                        hunk_count += 1
    else:
        raise RuntimeError()
    return hunk_count

def main_count_hunks():
    args = get_hunk_args()
    subfolders = sorted(os.listdir(args.patch_dir))
    results = {}
    for filename in subfolders:
        instance_id, _ = os.path.splitext(filename)
        print(instance_id)
        hunks_by_file = get_hunk_count(os.path.join(args.patch_dir, filename))
        results[instance_id] = hunks_by_file
    with open(args.output, "w") as f:
        json.dump(results, f, indent=4)
    print("Saved to", args.output)

def pred_count_hunks():
    args = get_hunk_args()
    subfolders = sorted(os.listdir(args.patch_dir))
    results = {}
    correct = {}
    if args.report:
        with open(args.report, "r") as f:
            report = json.load(f)
    for filename in subfolders:
        instance_id, _ = os.path.splitext(filename)
        pred_path = os.path.join(args.patch_dir, filename, f"{filename}.pred")
        if not os.path.isfile(pred_path):
            continue
        hunks_by_file = get_hunk_count(pred_path)
        results[hunks_by_file] = results.get(hunks_by_file, 0) + 1
        if args.report and filename in report["resolved_ids"]:
            correct[hunks_by_file] = correct.get(hunks_by_file, 0) + 1
    print(json.dumps(dict(sorted(results.items())), indent=4))
    print(json.dumps(dict(sorted(correct.items())), indent=4))

### For checking repetition in trajectories

def get_rep_args():
    parser = argparse.ArgumentParser()
    # To extract edited lines in ground truth patches for each instance
    parser.add_argument('-d', '--traj_dir')
    return parser.parse_args()

def main_repetition():
    args = get_rep_args()
    subfolders = sorted(os.listdir(args.traj_dir))
    for folder in subfolders:
        traj_path = os.path.join(args.traj_dir, folder, f"{folder}.traj")


### For getting call pairs to for the task of finding the call path between

def remove_lineno(fn):
    split_fn = fn.split("::")
    if len(split_fn) == 3:
        return "::".join([split_fn[0], split_fn[2]]), "::".join([split_fn[0], split_fn[1]])
    return fn


def clean_call_path(call_path):
    ret_call_path = copy.deepcopy(call_path)
    for i in range(len(ret_call_path)-1, -1, -1):
        if ret_call_path[i].endswith("::wrapper"):
            ret_call_path.pop(i)
        elif "reproduce.py" in ret_call_path[i]:
            ret_call_path.pop(i)
    return ret_call_path

def get_fn_pairs(results_file, max_len):
    fn_pairs = []
    with open(results_file, "r") as f:
        path_list = [json.loads(line) for line in f.readlines()]
    truncate_len = len("/testbed/")
    for path_dict in path_list:
        for call_path in path_dict["paths"]:
            call_path = clean_call_path(call_path)
            start_fn, start_lineno = remove_lineno(call_path[-max_len:][0][truncate_len:])
            end_fn, end_lineno = remove_lineno(call_path[-1][truncate_len:])
            fn_pair = {"start": start_fn, 
                       "start_lineno": start_lineno,
                       "end": end_fn,
                       "end_lineno": end_lineno, 
                       "length": min(max_len-1, len(call_path)-1),
                       "path": call_path[-max_len:]}
            if fn_pair not in fn_pairs:
                fn_pairs.append(fn_pair) # subtract one because [-2] -> [-1] is a path of length=1
    fn_pairs = sorted(fn_pairs, key=lambda x: x["length"], reverse=True)
    return fn_pairs

def main_call_pairs():
    args = get_args()
    subfolders = sorted(os.listdir(args.label_dir))
    if not os.path.exists(args.output_dir):
        os.mkdir(args.output_dir)
    for instance_id in subfolders:
        if not os.path.isfile(os.path.join(args.label_dir, instance_id, f'results.jsonl')) or \
            not has_ground_truth(os.path.join(args.label_dir, instance_id, f'results.jsonl')):
            continue
        else:
            with open(os.path.join(args.output_dir, f'{instance_id}.json'), "w") as f:
                results_file = os.path.join(args.label_dir, instance_id, f'results.jsonl')
                fn_pairs = get_fn_pairs(results_file, max_len=int(args.max_len))
                json.dump(fn_pairs, f, indent=4)

### For rephrasing function explanations as questions
import anthropic
import yaml
from jinja2 import Template

def get_yaml(file):
    c = {}
    with open(file) as fh:
        y = yaml.safe_load(fh)
        for key in y:
            c[key] = y[key]
    return c

def main_create_questions():
    PAIR_DIR = "../swe_bench_paths/data/connect/"
    args = get_args()
    config = get_yaml(args.config)
    directory = args.directory
    subfolders = sorted(os.listdir(directory))
    client = anthropic.Anthropic()
    if not os.path.exists(args.output_dir):
        os.mkdir(args.output_dir)
    for i, name in enumerate(subfolders):
        print(f'=====\n{name} {i}/{len(subfolders)}...')
        path = os.path.join(directory, name, name + "_traj.md")
        if not os.path.isfile(path):
            print(f'Skipping {path}')
            continue
        with open(path, "r") as rf:
            try:
                explanation = re.findall(r"<output>(.*?)</output>", rf.read(), re.DOTALL)
                explanation = explanation[0]
            except:
                print("Error:", explanation)
                continue
            
            # Create prompt
            task_prompt = Template(config["templates"]["instance_template"]).render(description=explanation)
            message = client.messages.create(
                model="claude-3-7-sonnet-20250219",
                temperature=0.0,
                max_tokens=2048,
                system=config["templates"]["system_template"],
                messages=[
                            {
                                "role": "user",
                                "content": [
                                    {
                                        "type": "text",
                                        "text": task_prompt
                                    }
                                ]
                            }
                        ]
            )  
            output = message.content[0].text
            try:
                with open(os.path.join(PAIR_DIR, f"{name}.json"), "r") as f:
                    doc = json.load(f)[0]
                    start_fn = doc["start"]
                    end_fn = doc["end"]
                with open(os.path.join(args.output_dir, f"{name}.txt"), "w") as f:
                    text = re.findall(r"<question>(.*?)</question>", output, re.DOTALL)[0]
                    question = {"start_fn": start_fn, "text": text, "end_fn": end_fn}
                    print("\t", question)
                    json.dump(question, f)
            except:
                print(f'Not found for {name}: {output}')

if __name__ == "__main__":
    # main_call_pairs()
    # main_create_questions()
    #main_count_hunks()
    pred_count_hunks()
    # main_patch_lines()