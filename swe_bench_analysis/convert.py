import argparse
import json
import os
import yaml

def get_args():
    parser = argparse.ArgumentParser()
    parser.add_argument('-l','--labels', help='')
    return parser.parse_args()

def main_find():
    """
    args.directory is trajectories
    args.labels is swe_bench_paths/data/connect
    """
    args = get_args()
    subfolders = sorted(os.listdir(args.labels))
    yaml_save = []
    for instance_id in subfolders:
        instance_id = instance_id.split(".")[0]
        ### Changes
        # traj_path = os.path.join(args.directory, instance_id, f"{instance_id}_traj.md")
        # if not os.path.isfile(traj_path):
        #     continue
        print(instance_id, "===================")

        with open(f"questions/{instance_id}.txt", "r") as f:
            question = "w" + json.loads(f.read())["text"][1:]
        ### Changes

        label_path = os.path.join(args.labels, f"{instance_id}.json")
        if not os.path.isfile(label_path):
            continue
        with open(label_path, "r") as f:
            labels = json.load(f)
            gold_answer = labels[0]["end"]

        # Eval
        instance_prefix, instance_suffix = instance_id.split("__")
        save = {"extra_fields": {"call_path": labels[0]["path"], 
                                 "end_fn": labels[0]["end"], 
                                 "start_fn": labels[0]["start"], 
                                 "question": question},
                "id": instance_id,
                "image_name": f"swebench/sweb.eval.x86_64.{instance_prefix}_1776_{instance_suffix}",
                "problem_statement": "n/a",
                "repo_name": "testbed"
        }
        yaml_save.append(save)
    with open("/weka/oe-adapt-default/ethans/datagen/datagen/data_find/eval_instances.yaml", "w") as f:
        yaml.safe_dump(yaml_save, f, indent=2)

# - extra_fields:
#     call_path:
#     - pandas/core/dtypes/dtypes.py::CategoricalDtype.__repr__
#     - pandas/core/strings/accessor.py::StringMethods.rstrip
#     - pandas/core/strings/accessor.py::StringMethods._wrap_result
#     - pandas/core/indexes/multi.py::MultiIndex.get_level_values
#     - pandas/core/indexes/multi.py::MultiIndex._get_level_values
#     end_fn: pandas/core/indexes/multi.py::MultiIndex._get_level_values
#     start_fn: pandas/core/dtypes/dtypes.py::CategoricalDtype.__repr__
#     question: what internal method retrieves values from a specific level of a MultiIndex?
#   id: pandas_10001
#   image_name: jyangballin/swesmith.x86_64.pandas-dev_1776_pandas.95280573
#   problem_statement: n/a
#   repo_name: testbed

main_find()