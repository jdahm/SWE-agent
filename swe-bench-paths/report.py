import argparse
import json
import os



def get_args():
    parser = argparse.ArgumentParser()
    parser.add_argument('-d','--directory', help='directory of trajectories', default="/Users/ethans/Code/SWE-agent/trajectories/ethans/250225_anthropic_filemap_simple_review__anthropic/claude-3-7-sonnet-20250219__t-0.00__p-1.00__c-2.00___swe_bench_lite_test/")
    return parser.parse_args()

def main():
    args = get_args()
    directory = args.directory
    subfolders = sorted(os.listdir(directory))
    failures = []
    success_no_path = []
    success_path = []
    for i, name in enumerate(subfolders):
        file_path = os.path.join(directory, name, "ground_truth.jsonl")
        if not os.path.exists(file_path):
            failures.append(name)
        else:
            # with open(file_path, "r") as f:
            #     results = f.readlines()
            #     if len(results) > 0:
            #         indirect_ground_truth = json.loads(results[1])
            #         indirect_files = indirect_ground_truth["data"]
            #         for file in list(indirect_files.keys()):
            #             if len(indirect_files[file]) == 0:
            #                 indirect_files.pop(file)
            # if len(results) > 0:
            #     with open(file_path, "w") as f:
            #         indirect_ground_truth["data"] = indirect_files
            #         results[1] = json.dumps(indirect_ground_truth)
            #         f.writelines(results)
                 
            success = 0
            for i, res in enumerate(results):
                if res.strip() == "" or json.loads(res).get("paths") is None:
                    continue
                elif len(json.loads(res).get("paths")) == 0:
                    success = 0.5 if success == 0 else success
                else:
                    success = 1
            if success == 0:
                failures.append(name)
            elif success == 0.5:
                success_no_path.append(name)
            else:
                success_path.append(name)
    
    print("FAILURES ===", len(failures))
    for name in failures:
        print("\t" + name)
    print("SUCCESS NO PATH ===", len(success_no_path))
    for name in success_no_path:
        print("\t" + name)
    print("SUCCESS ===", len(success_path))
    for name in success_path:
        print("\t" + name)

main()