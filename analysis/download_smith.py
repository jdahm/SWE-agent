import datasets
import json

ds = datasets.load_dataset("SWE-bench/SWE-smith-trajectories", split="train")

for i, sample in enumerate(ds):
    with open(f"swe_smith_{i}.json", "w") as f:
        json.dump(sample, f)
    if i > 5:
        break