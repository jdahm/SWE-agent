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
    a_acc = {}
    b_acc = {}
    a_false_b_true = []
    a_true_b_false = []
    subfolders = sorted(os.listdir(directory))
    for i, name in enumerate(subfolders):
        fileset_path = os.path.join(directory, name, "ground_truth.jsonl")
        if os.path.isfile(fileset_path):
            with open(os.path.join(directory, name, "ground_truth.jsonl"), "r") as f:
                lines = f.readlines()
                if len(lines) > 0 and len(json.loads(lines[0])["data"]) > 0:
                    if name in a["resolved_ids"]:
                        a_acc[name] = True
                    else:
                        a_acc[name] = False
                    if name in b["resolved_ids"]:
                        b_acc[name] = True
                    else:
                        b_acc[name] = False
                    if a_acc[name] and not b_acc[name]:
                        a_true_b_false.append(name)
                    elif not a_acc[name] and b_acc[name]:
                        a_false_b_true.append(name)
                    
    print(f'{args.a} accuracy: {sum(a_acc.values()) / len(a_acc.values())}')
    print(f'{args.b} accuracy: {sum(b_acc.values()) / len(b_acc.values())}') 
    print(f'{args.a} true flip {args.b} false: {a_true_b_false}')
    print(f'{args.a} false flip {args.b} true: {a_false_b_true}')
 
if __name__ == "__main__":
    main()