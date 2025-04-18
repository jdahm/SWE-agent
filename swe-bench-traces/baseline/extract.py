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
    parser.add_argument('-c','--config', help='configuration file name', default="swe-bench-traces/baseline/config.yaml")
    parser.add_argument('-d','--directory', help='directory of trajectories', default="trajectories/ethans/250225_anthropic_filemap_simple_review__anthropic/claude-3-7-sonnet-20250219__t-0.00__p-1.00__c-2.00___swe_bench_lite_test/")
    parser.add_argument('-o','--output', help='output file name', default="swe-bench-traces/output.jsonl")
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
    for i, name in enumerate(subfolders):
        print(f'=====\n{name} {i}/{len(subfolders)}...')
        path = os.path.join(directory, name, name + ".traj")
        if not os.path.isfile(path):
            print(f'Skipping {path}')
            continue
        with open(path, "r") as rf:
            content = json.load(rf)
            prompt = content["trajectory"][0]["messages"][1]["content"][0]["text"]
            pr_text = re.findall(r"<pr_description>(.*?)</pr_description>", prompt, re.DOTALL)[0]

            # Create prompt
            task_prompt = Template(config["templates"]["instance_template"]).render(pr=pr_text)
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
                code = re.findall(r"<trace>(.*?)</trace>", output, re.DOTALL)[0]
                print(f'{name}\nPR: {pr_text}\nTrace: {code}')
                output_file.write(json.dumps({"id": name, "code": code, "pr_text": pr_text}) + "\n")
            except:
                print(f'Not found for {name}:\nPR: {pr_text}\n')
    output_file.close()

if __name__ == "__main__":
    load_dotenv()
    client = anthropic.Anthropic()
    main(client)