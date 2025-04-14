#!/usr/bin/env bash

set -ex

gantry run \
  --install 'pip install -e .' \
  --workspace ai2/ethans \
  --allow-dirty \
  --task-name swebench \
  --description "swebench lite call paths" \
  --priority high \
  --preemptible \
  --cluster ai2/saturn-cirrascale \
  --cluster ai2/neptune-cirrascale \
  --cpus 16 \
  --gpus 0 \
  --budget ai2/allennlp \
  --weka oe-adapt-default:/weka/oe-adapt-default \
  --shared-memory 10GiB \
  --yes \
  --timeout=-1 \
  -- /bin/bash -c "bash swebench.sh"