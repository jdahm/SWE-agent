MODEL_NAME=$1
shift

PORT=$1
shift

DO_SAMPLE=$1
shift

TPS=$1
shift

SEED=$1
shift

echo "MODEL_NAME=$MODEL_NAME"
echo "PORT=$PORT, should be >20000, note will be served in 8000 externally"

export MODEL_NAME=$MODEL_NAME
export SERVING_PORT=$PORT

workspace="ai2/open-coding-agent-dev"

if [[ -n "$DO_SAMPLE" ]]; then
    export DO_SAMPLE=$DO_SAMPLE
    echo "DO_SAMPLE=$DO_SAMPLE"
else
    export DO_SAMPLE="True"
    echo "DEFAULT DO_SAMPLE=True"
fi

if [[ -n "$TPS" ]]; then
    export TPS=$TPS
    echo "TENSOR PARALLEL SIZE=$TPS"
else
    export TPS="4"
    echo "DEFAULT TENSOR PARALLEL SIZE=4"
fi

if [[ -n "$SEED" ]]; then
    export SEED=$SEED
    echo "SEED=$SEED"
else
    export SEED="42"
    echo "SEED=42"
fi

if [[ "$MODEL_NAME" == *"Mistral"* ]]; then
    echo "sglang_start_mistral.yaml"
    cat /weka/oe-adapt-default/ethans/SWE-agent/sglang_start_mistral.yaml | envsubst '${MODEL_NAME} ${SERVING_PORT} ${DO_SAMPLE} ${TPS} ${SEED}' | beaker experiment create --workspace $workspace -
elif [[ "$MODEL_NAME" == *"Devstral"* ]]; then
    echo "server_start_mistral.yaml"
    cat /weka/oe-adapt-default/ethans/SWE-agent/server_start_mistral.yaml | envsubst '${MODEL_NAME} ${SERVING_PORT} ${DO_SAMPLE} ${TPS} ${SEED}' | beaker experiment create --workspace $workspace -
elif [[ "$MODEL_NAME" == *"SWE-agent-LM"* ]]; then
    echo "server_start_swesmith.yaml"
    cat /weka/oe-adapt-default/ethans/SWE-agent/server_start_swesmith.yaml | envsubst '${MODEL_NAME} ${SERVING_PORT} ${DO_SAMPLE} ${TPS} ${SEED}' | beaker experiment create --workspace $workspace -
elif [[ "$MODEL_NAME" == *"Kimi"* ]]; then
    echo "server_start_multinode.yaml"
    cat /weka/oe-adapt-default/ethans/SWE-agent/server_start_multinode.yaml | envsubst '${MODEL_NAME} ${SERVING_PORT} ${DO_SAMPLE} ${SEED}' | beaker experiment create --workspace $workspace -
elif [[ "$MODEL_NAME" == *"Qwen3-Coder"* ]]; then
    echo "server_start_multinode_qwencoder.yaml"
    cat /weka/oe-adapt-default/ethans/SWE-agent/server_start_multinode_qwencoder.yaml | envsubst '${MODEL_NAME} ${SERVING_PORT} ${DO_SAMPLE} ${SEED}' | beaker experiment create --workspace $workspace -
elif [[ "$MODEL_NAME" == "GLM-4.5" ]]; then
    echo "server_start_multinode_sglang.yaml"
    # cat /weka/oe-adapt-default/ethans/SWE-agent/server_start_glm.yaml | envsubst '${MODEL_NAME} ${SERVING_PORT} ${DO_SAMPLE} ${TPS} ${SEED}' | beaker experiment create --workspace $workspace -
    cat /weka/oe-adapt-default/ethans/SWE-agent/server_start_multinode_sglang.yaml | envsubst '${MODEL_NAME} ${SERVING_PORT} ${DO_SAMPLE} ${TPS} ${SEED}' | beaker experiment create --workspace $workspace -
elif [[ "$MODEL_NAME" == "GLM-4"* ]]; then
    echo "sglang_start_glm.yaml"
    # cat /weka/oe-adapt-default/ethans/SWE-agent/server_start_glm.yaml | envsubst '${MODEL_NAME} ${SERVING_PORT} ${DO_SAMPLE} ${TPS} ${SEED}' | beaker experiment create --workspace $workspace -
    cat /weka/oe-adapt-default/ethans/SWE-agent/sglang_start_glm.yaml | envsubst '${MODEL_NAME} ${SERVING_PORT} ${DO_SAMPLE} ${TPS} ${SEED}' | beaker experiment create --workspace $workspace -
else
    echo "server_start_cluster.yaml"
    cat /weka/oe-adapt-default/ethans/SWE-agent/server_start_cluster.yaml | envsubst '${MODEL_NAME} ${SERVING_PORT} ${DO_SAMPLE} ${TPS} ${SEED}' | beaker experiment create --workspace $workspace -
fi
