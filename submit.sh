if [ "$#" -eq 6 ]; then
    echo "Script: $1"
    echo "Directory: $2"
    echo "Search Model: $3"
    echo "Search Seed: $4"
    echo "Edit Model: $5"
    echo "Edit Seed: $6"
    echo "Extra Params (separate by ::): $7"

    if [[ "$3" == *"Devstral"* ]]; then
        SEARCH_GPU_COUNT=8
    elif [[ "$3" == *"8B"* ]]; then
        SEARCH_GPU_COUNT=2
    else
        SEARCH_GPU_COUNT=4
    fi

    if [[ "$5" == *"Devstral"* ]]; then
        EDIT_GPU_COUNT=8
    elif [[ "$5" == *"8B"* ]]; then
        EDIT_GPU_COUNT=2
    else
        EDIT_GPU_COUNT=4
    fi

    min=23000
    max=30000
    search_port=$(( RANDOM % (max - min + 1) + min ))
    edit_port=$(( RANDOM % (max - min + 1) + min ))

    json=$(cat <<EOF
    {
        "search_agent": 
            {
                "name": "$3",
                "gpu_count": $SEARCH_GPU_COUNT,
                "port": $search_port,
                "seed": $4,
                "sample": "false"
            },
        "edit_agent":
            {
                "name": "$5",
                "gpu_count": $EDIT_GPU_COUNT,
                "port": $edit_port,
                "seed": $6,
                "sample": "false"
            },
        "metadata":
            {
                "script_name": "$1",
                "expt_name": "$2",
                "extra_commands": "$7"
            }
    }
EOF
    )
elif [ "$#" -eq 4 ]; then
    echo "Script: $1"
    echo "Directory: $2"
    echo "Model: $3"
    echo "SEED: $4"

    if [[ "$3" == *"32B"* || "$3" == *"27"* ]]; then
        GPU_COUNT=4
    else
        GPU_COUNT=2
    fi

    min=23000
    max=30000
    port=$(( RANDOM % (max - min + 1) + min ))

    json=$(cat <<EOF
    {
        "agent": 
            {
                "name": "$3",
                "gpu_count": $GPU_COUNT,
                "port": $port,
                "seed": $4,
                "sample": "false"
            },
        "metadata":
            {
                "script_name": "$1",
                "expt_name": "$2",
                "extra_commands": ""
            }
    }
EOF
    )
else
    echo "Error: You must provide exactly 4 or 6 arguments."
    exit 1
fi


echo "$json" > submit_config.json

python submit.py --config submit_config.json

bash submit_cmds/$2.sh

echo "submit_cmds/$2.sh"