import os
import subprocess
import multiprocessing
from functools import partial
import json

fileone = "/weka/oe-adapt-default/ethans/SWE-agent/sb-cli-reports/swe-bench_lite__test__qwen3.2-8b-nothink-qwen3-8b-fuzzy_custom_run3.json"
filetwo = "/weka/oe-adapt-default/ethans/SWE-agent/sb-cli-reports/swe-bench_lite__test__qwen3.2-8b-nothink-qwen3-8b-fuzzy_custom_run6.json"
filethree = "/weka/oe-adapt-default/ethans/SWE-agent/sb-cli-reports/swe-bench_lite__test__qwen3.2-8b-nothink-qwen3-8b-fuzzyreal_custom_run1.json"
compressone = "/weka/oe-adapt-default/ethans/SWE-agent/sb-cli-reports/swe-bench_lite__test__compress1.json"

with open(fileone, "r") as f:
    fileone_report = json.load(f)

with open(filetwo, "r") as f:
    filetwo_report = json.load(f)

with open(filethree, "r") as f:
    filethree_report = json.load(f)

with open(compressone, "r") as f:
    compressone_report = json.load(f)

all_wrong = set(fileone_report["unresolved_ids"]).intersection(filetwo_report["unresolved_ids"]).intersection(filethree_report["unresolved_ids"]).intersection(compressone_report["resolved_ids"])
print(all_wrong)