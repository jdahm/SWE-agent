#!/usr/bin/env bash

set -ex

MODEL_NAME=$1
REQUESTED_PORT=$2

echo "MODEL_NAME=$MODEL_NAME"
echo "REQUESTED_PORT=$REQUESTED_PORT"

NUM_NODES=2
gantry run \
  --install 'pip install -e .' \
  --workspace ai2/ethans \
  --allow-dirty \
  --task-name ethans_gantry \
  --description "ethans gantry test" \
  --priority high \
  --preemptible \
  --cluster ai2/ceres-cirrascale \
  --cluster ai2/jupiter-cirrascale-2 \
  --cluster ai2/saturn-cirrascale \
  --gpus 8 \
  --replicas "${NUM_NODES}" \
  --leader-selection \
  --host-networking \
  --budget ai2/allennlp \
  --weka oe-training-default:/weka/oe-training-default \
  --weka oe-adapt-default:/weka/oe-adapt-default \
  --propagate-failure \
  --propagate-preemption \
  --synchronized-start-timeout 90m \
  --shared-memory 10GiB \
  --yes \
  --timeout=-1 \
  -- /bin/bash -c "bash start_server.sh \$BEAKER_LEADER_REPLICA_HOSTNAME ${NUM_NODES} \$BEAKER_REPLICA_RANK ${MODEL_NAME} ${REQUESTED_PORT}"