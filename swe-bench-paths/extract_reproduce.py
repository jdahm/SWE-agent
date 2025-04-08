import anthropic
import argparse
import json
import os
import re
import yaml

from dotenv import load_dotenv
from jinja2 import Template

def get_args():
    parser = argparse.ArgumentParser()
    parser.add_argument('-c','--config', help='configuration file name', default="swe-bench-paths/config.yaml")
    parser.add_argument('-d','--directory', help='directory of trajectories', default="/Users/ethans/Code/SWE-agent/trajectories/ethans/250225_anthropic_filemap_simple_review__anthropic/claude-3-7-sonnet-20250219__t-0.00__p-1.00__c-2.00___swe_bench_lite_test/")
    parser.add_argument('-o','--output', help='output file name', default="swe-bench-paths/output.jsonl")
    return parser.parse_args()

def get_yaml(file):
    c = {}
    with open(file) as fh:
        y = yaml.safe_load(fh)
        for key in y:
            c[key] = y[key]

    return c

def main(client):
    args = get_args()
    config = get_yaml(args.config)
    directory = args.directory

    output_file = open(args.output, "w")

    subfolders = sorted(os.listdir(directory))
    skipped = []
    for i, name in enumerate(subfolders):
        print(f'{name} {i}/{len(subfolders)}...')
        output = {}
        path = os.path.join(directory, name, name + "_traj.md")
        ### REMOVE
        if "__" not in name:
            continue
        ### REMOVE
        # if not os.path.isfile(path):
        #     skipped.append(path)
        #     continue
        # with open(path, "r") as rf:
        #     content = rf.read()
        #     task_prompt = Template(config["templates"]["instance_template"]).render(trajectory=content)
        #     message = client.messages.create(
        #         model="claude-3-7-sonnet-20250219",
        #         temperature=0.0,
        #         max_tokens=2048,
        #         system=config["templates"]["system_template"],
        #         messages=[
        #                     {
        #                         "role": "user",
        #                         "content": [
        #                             {
        #                                 "type": "text",
        #                                 "text": task_prompt
        #                             }
        #                         ]
        #                     }
        #                 ]
        #     )  
        #     output = message.content[0].text
        #     try:
        #         code = re.findall(r"<code>(.*?)</code>", output, re.DOTALL)[0]
        #     except:

        #     print(f'{name}:\n{code}\n')
        # output_file.write(json.dumps({"id": name, "code": ""}) + "\n")
        with open(path, "r") as f:
            text = f.read()
        with open(f"swe-bench-paths/ground_truth/patch/{name}.patch", "w") as f:
            code = re.findall(r"## Patch\n```diff\n(.*?)```", text, re.DOTALL)[0]
            f.write(code)
    output_file.close()
    print(f"Skipped files:", skipped)

if __name__ == "__main__":
    load_dotenv()
    client = anthropic.Anthropic()
    main(client)