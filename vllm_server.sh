MODEL_NAME=$1
shift

PORT=$1
shift

echo "MODEL_NAME=$MODEL_NAME"
echo "PORT=$PORT, should be >20000"

export MODEL_NAME=$MODEL_NAME
export SERVING_PORT=$PORT

beaker experiment create server_start.yaml