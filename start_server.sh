#!/usr/bin/env bash

set -exuo pipefail
IFS=$'\n\t'

BEAKER_LEADER_REPLICA_HOSTNAME=$1
shift

NUM_NODES=$1
shift

BEAKER_REPLICA_RANK=$1
shift

MODEL_NAME=$1
shift

PORT=$1
shift

# Force processes to synchronize at init_process_group
export TORCH_DIST_INIT_BARRIER=1
# Tell OLMo all ranks share the same filesystem for checkpoints.
export OLMO_SHARED_FS=1
export NCCL_DEBUG=INFO
export NCCL_IB_HCA="^=mlx5_bond_0"
export NCCL_SOCKET_IFNAME=ib
echo "NCCL_SOCKET_IFNAME=$NCCL_SOCKET_IFNAME"
echo "HOSTNAME=$BEAKER_LEADER_REPLICA_HOSTNAME"
echo "MODEL_NAME=$MODEL_NAME"
echo "PORT=$PORT"

cd /weka/oe-adapt-default/ethans/SWE-agent
vllm serve $MODEL_NAME --port $PORT --tensor-parallel-size 8 --pipeline-parallel-size 2