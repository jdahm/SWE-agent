import argparse
import copy
import difflib
import json
import os

from tqdm import tqdm

EDIT_PROMPT = "Can you help me implement"
FINISH_TOKEN = "</think>"
STUCK_THRESHOLD = 0.4

def get_args():
    parser = argparse.ArgumentParser()
    parser.add_argument('-d','--directory', help='directory of generated trajectories using model')
    parser.add_argument('-v', '--verbose', action='store_true')
    return parser.parse_args()

def get_last_message(step, idx=-1):
    try:
        return step["messages"][idx]["content"][0]["text"]
    except IndexError as e:
        return ""
    
def get_start_of_edit(traj):
    for i, step in enumerate(traj):
        if EDIT_PROMPT in get_last_message(step) or EDIT_PROMPT in get_last_message(step, -3):
            return i
    return len(traj)

def stuck_actions(traj):
    # list of range to string
    repeated_actions = []
    current_action = None
    current_observation = None
    start_idx = 0
    for i, traj_item in enumerate(traj):
        if current_action is None:
            current_action = traj_item["action"]
        elif difflib.SequenceMatcher(None, 
                                     traj_item["action"], 
                                     current_action).ratio() < 0.95:
            end_idx = i - 1
            if end_idx - start_idx > 0:
                repeated_actions.append({"range": [start_idx, end_idx], "action": current_action[:50]})
            current_action = traj_item["action"]
            start_idx = i
    end_idx = len(traj) - 1
    if start_idx - end_idx > 0:
        repeated_actions.append({"range": [start_idx, end_idx], "action": current_action})
    return repeated_actions

def repeat_actions(traj):
    # list of range to string
    repeated_actions = []
    current_action = None
    current_observation = None
    start_idx = 0
    for i, traj_item in enumerate(traj):
        if current_action is None:
            current_action = traj_item["action"]
        elif traj_item["action"] != current_action:
            end_idx = i - 1
            if end_idx - start_idx > 0:
                repeated_actions.append({"range": [start_idx, end_idx], "action": current_action[:50]})
            current_action = traj_item["action"]
            start_idx = i
    end_idx = len(traj) - 1
    if start_idx - end_idx > 0:
        repeated_actions.append({"range": [start_idx, end_idx], "action": current_action})
    return repeated_actions

def repeat_thinks(traj):
    repeated_thoughts = []
    current_thought = None
    start_idx = 0
    for i, traj_item in enumerate(traj):
        if current_thought is None:
            current_thought = traj_item["thought"]
        elif difflib.SequenceMatcher(None, traj_item["thought"], current_thought).ratio() < 0.92:
            end_idx = i - 1
            if end_idx - start_idx > 0:
                repeated_thoughts.append({"range": [start_idx, end_idx], "thought": current_thought[:50]})
            current_thought = traj_item["thought"]
            start_idx = i
    end_idx = len(traj) - 1
    if start_idx - end_idx > 0:
        repeated_thoughts.append({"range": [start_idx, end_idx], "thought": current_thought})
    return repeated_thoughts

def check_contains(stepno, steprange):
    return stepno >= steprange[0] and stepno <= steprange[1]

def main():
    args = get_args()
    report_id = args.directory.strip('/').split('/')[-1]
    report_path = f"/weka/oe-adapt-default/ethans/SWE-agent/sb-cli-reports/swe-bench_verified__test__{report_id}.json"
    with open(report_path, "r") as f:
        report = json.load(f)
    results_by_resolved = {"resolved": {}, "unresolved": {}}
    for key in results_by_resolved:
        results_by_resolved[key] = {"submit": 0, 
                                    "exit_format": 0, 
                                    "exit_repeat_action": 0, 
                                    "exit_repeat_thought": 0, 
                                    "exit_stuck_action": 0, # When issue multiple repeated actions that are very similar - suggest stuck
                                    "submit_repeat_action": 0,
                                    "submit_repeat_thought": 0,
                                    "submit_stuck_action": 0,
                                    "infinite_think": 0,
                                    "other": {"count": 0, "instances": []}}
    subfolders = sorted(os.listdir(args.directory))
    for instance_id in tqdm(subfolders):
        traj_path = os.path.join(args.directory, instance_id, f"{instance_id}.traj")
        trace_path = os.path.join(args.directory, instance_id, f"{instance_id}.trace.log")
        if not os.path.isfile(traj_path):
            continue
        with open(traj_path, "r") as f:
            traj_dict = json.load(f)
        with open(trace_path, "r") as f:
            trace_text = f.read()
        exit_status = traj_dict["info"]["exit_status"]
        resolved_status = "resolved" if instance_id in report["resolved_ids"] else "unresolved"
        traj = traj_dict["trajectory"]

        second_to_last_idx = len(traj) - 1
        third_to_last_idx = len(traj) - 2
        # fourth_to_last_idx = len(traj_dict) - 4
        repeated_actions = repeat_actions(traj)
        stucked_actions = stuck_actions(traj)
        repeated_thoughts = repeat_thinks(traj)
        result_partition = results_by_resolved[resolved_status]
        
        prev = copy.deepcopy(results_by_resolved[resolved_status])

        # Label the outcome of the instance
        if exit_status == "submitted":
            result_partition["submit"] += 1
        elif exit_status == "submitted (exit_context)":
            if any([check_contains(second_to_last_idx, action["range"]) or check_contains(third_to_last_idx, action["range"]) for action in repeated_actions]):
                result_partition["submit_repeat_action"] += 1
            elif any([check_contains(second_to_last_idx, thought["range"]) or check_contains(third_to_last_idx, thought["range"]) for thought in repeated_thoughts]):
                result_partition["submit_repeat_thought"] += 1
            elif len(stucked_actions) > 0 and max([stuck["range"][1]-stuck["range"][0] for stuck in stucked_actions]) / (len(traj)-get_start_of_edit(traj)-1) > STUCK_THRESHOLD:
                result_partition["submit_stuck_action"] += 1
            else:
                result_partition["other"]["count"] += 1
                result_partition["other"]["instances"].append(f"{instance_id} {exit_status}")
        elif exit_status == "exit_context":
            if any([check_contains(second_to_last_idx, action["range"]) or check_contains(third_to_last_idx, action["range"]) for action in repeated_actions]):
                result_partition["exit_repeat_action"] += 1
            elif any([check_contains(second_to_last_idx, thought["range"]) or check_contains(third_to_last_idx, thought["range"])  for thought in repeated_thoughts]):
                result_partition["exit_repeat_thought"] += 1
            elif FINISH_TOKEN not in traj[-2]["response"] or ("Exit due to context window" in trace_text and "STEP 17" not in trace_text):
                result_partition["infinite_think"] += 1
            elif len(stucked_actions) > 0 and max([stuck["range"][1]-stuck["range"][0] for stuck in stucked_actions]) / (len(traj)-get_start_of_edit(traj)) > STUCK_THRESHOLD:
                result_partition["exit_stuck_action"] += 1
            else:
                result_partition["other"]["count"] += 1
                result_partition["other"]["instances"].append(f"{instance_id} {exit_status}")
        elif "exit_format" in exit_status:
            result_partition["exit_format"] += 1
        else:
            result_partition["other"]["count"] += 1
            result_partition["other"]["instances"].append(f"{instance_id} {exit_status}")

        if args.verbose:
            print(instance_id, "=====")
            found_key = False
            for key in results_by_resolved[resolved_status]:
                if key != "other" and results_by_resolved[resolved_status][key] - prev[key] > 0:
                    print(key)
                    found_key = True
                    break
            if not found_key:
                print("other")
            print("ACTIONS:")
            print(repeated_actions)
            print("STUCK:")
            print(stucked_actions)
            print("THOUGHTS")
            print(repeated_thoughts)

    with open(os.path.join(args.directory, "errors.json"), "w") as f:
        json.dump(results_by_resolved, f, indent=4)
    print(json.dumps(results_by_resolved, indent=4))

if __name__ == "__main__":
    main()