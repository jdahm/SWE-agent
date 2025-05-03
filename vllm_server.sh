MODEL_NAME=$1
shift

PORT=$1
shift

echo "MODEL_NAME=$MODEL_NAME"
echo "PORT=$PORT, should be >20000, note will be served in 8000 externally"

export MODEL_NAME=$MODEL_NAME
export SERVING_PORT=$PORT

cat server_start_one.yaml | envsubst '${MODEL_NAME} ${SERVING_PORT}' | beaker experiment create --workspace ai2/ethans -