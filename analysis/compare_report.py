import argparse
import json
import os

def get_args():
    parser = argparse.ArgumentParser()
    parser.add_argument('-a','--a', help='path to first report', default="")
    parser.add_argument('-b','--b', help='path to second report', default="")
    parser.add_argument('-gt','--gt', help='path to ground truth directory', default="")
    return parser.parse_args()

def main():
    args = get_args()
    directory = args.gt
    with open(args.a, "r") as f:
        a = json.load(f)
    with open(args.b, "r") as f:
        b = json.load(f)
    a_acc = []
    b_acc = []
    subfolders = sorted(os.listdir(directory))
    for i, name in enumerate(subfolders):
        fileset_path = os.path.join(directory, name, "ground_truth.jsonl")
        if os.path.isfile(fileset_path):
            with open(os.path.join(directory, name, "ground_truth.jsonl"), "r") as f:
                lines = f.readlines()
                if len(lines) > 0 and len(json.loads(lines[0])["data"]) > 0:
                    if name in a["resolved_ids"]:
                        a_acc.append(1)
                    else:
                        a_acc.append(0)
                    if name in b["resolved_ids"]:
                        b_acc.append(1)
                    else:
                        b_acc.append(0)
    print(f'{args.a} accuracy: {sum(a_acc) / len(a_acc)}')
    print(f'{args.b} accuracy: {sum(b_acc) / len(b_acc)}') 
 
if __name__ == "__main__":
    main()