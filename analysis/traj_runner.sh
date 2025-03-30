#!/bin/bash

# Set the parent directory containing subfolders
PARENT_DIR="$1"

# Set the script to apply to each file
SCRIPT="traj_reader.py"

# Loop through each subfolder in the parent directory
for folder in "$PARENT_DIR"/*/; do
    # Remove trailing slash and extract folder name
    folder_name=$(basename "$folder")
    
    # Construct the file path
    target_file="$folder/${folder_name}.traj"
    
    # Check if the target file exists
    if [[ -f "$target_file" ]]; then
        echo "Processing $target_file with $SCRIPT"
        python "$SCRIPT" "$target_file" --output "$folder/${folder_name}_traj.md"
    else
        echo "File $target_file not found, skipping..."
    fi
done
