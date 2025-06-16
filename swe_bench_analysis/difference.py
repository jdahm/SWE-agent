import argparse
import json

def get_args():
    parser = argparse.ArgumentParser()
    parser.add_argument('-a', '--a', nargs="+")
    parser.add_argument('-b', '--b', nargs="+")
    return parser.parse_args()

def get_overlaps(reports):
    correct = None
    incorrect = None
    for report in reports:
        with open(report, "r") as f:
            report = json.load(f)
        if correct is None:
            correct = set(report["resolved_ids"])
            incorrect = set(report["unresolved_ids"])
        else:
            correct = correct.intersection(report["resolved_ids"])
            incorrect = incorrect.intersection(report["unresolved_ids"])
    return correct, incorrect

def main():
    args = get_args()
    a_correct, a_incorrect = get_overlaps(args.a)
    b_correct, b_incorrect = get_overlaps(args.b)
    print("A gets right, B wrong:", a_correct.intersection(b_incorrect))
    print("A gets wrong, B right:", b_correct.intersection(a_incorrect))

main()