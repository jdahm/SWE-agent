import argparse
import json
import subprocess

arg_parser = argparse.ArgumentParser(
    description=""
)
# Required
arg_parser.add_argument("scriptfile")
args = arg_parser.parse_args()

with open(args.scriptfile, "r") as f:
    script_json = json.load(f)

found = False
for script in script_json:
    if script["done"] == 0:
        script["done"] = 0.5
        found = True
        break
with open(args.scriptfile, "w") as f:
    script_json = json.dump(script_json, f, indent=4)
if found:
    subprocess.run(script["move_cmd"].split(" "))
    subprocess.run(script["run_cmd"].split(" "))
