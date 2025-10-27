
echo "Script: $1"
echo "Search Model: $2"
echo "Edit Model: $3"

if [[ "$2" == *"stral"* ]]; then
    SEARCH_GPU_COUNT=8
elif [[ "$2" == *"8B"* ]]; then
    SEARCH_GPU_COUNT=2
else
    SEARCH_GPU_COUNT=4
fi

if [[ "$3" == *"stral"* ]]; then
    EDIT_GPU_COUNT=8
elif [[ "$3" == *"8B"* ]]; then
    EDIT_GPU_COUNT=2
else
    EDIT_GPU_COUNT=4
fi

min=23000
max=29000
search_port=$(( RANDOM % (max - min + 1) + min ))
edit_port=$(( RANDOM % (max - min + 1) + min ))

json=$(cat <<EOF
{
    "search_agent": 
        {
            "name": "$2",
            "gpu_count": $SEARCH_GPU_COUNT,
            "port": $search_port,
            "seed": 42,
            "sample": "false"
        },
    "edit_agent":
        {
            "name": "$3",
            "gpu_count": $EDIT_GPU_COUNT,
            "port": $edit_port,
            "seed": 42,
            "sample": "false"
        },
    "metadata":
        {
            "script_name": "$1",
            "all": "true"
        }
}
EOF
)


echo "$json" > submit_config.json

python submit.py --config submit_config.json