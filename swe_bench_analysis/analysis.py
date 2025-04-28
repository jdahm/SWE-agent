import argparse
import json

def get_args():
    parser = argparse.ArgumentParser()
    parser.add_argument('-a', '--a')
    parser.add_argument('-b', '--b')
    return parser.parse_args()

args = get_args()

with open(args.a, "r") as f:
    a = json.load(f)
# with open(args.b, "r") as f:
#     b = json.load(f) 

solved_no_explore = []
solved_yes_explore = []
unsolved_no_explore = []
unsolved_yes_explore = []
for instance_id in a:
    if a[instance_id]["solved"]:
        if a[instance_id]["max_depth"] == 0:
            solved_no_explore.append(instance_id)
        else:
            solved_yes_explore.append(instance_id)
    else:
        if a[instance_id]["max_depth"] == 0:
            unsolved_no_explore.append(instance_id)
        else:
            unsolved_yes_explore.append(instance_id)

print(f"Solved without exploring ({len(solved_no_explore)}):", solved_no_explore)
print(f"Solved with exploring ({len(solved_yes_explore)}):", solved_yes_explore)
print(f"Unsolved without exploring ({len(unsolved_no_explore)}):", unsolved_no_explore)
print(f"Unsolved with exploring ({len(unsolved_yes_explore)}):", unsolved_yes_explore)
