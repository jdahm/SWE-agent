import datasets
import os
from pathlib import Path

def format(sample):
    """Format the messages from a dataset sample into a markdown string."""
    formatted = "# INTERACTION LOG\n\n"
    
    # Get messages from the sample
    messages = sample["messages"]
    
    # Track conversation turns
    turn_counter = 0
    
    # First message is often system message
    if messages and messages[0]["role"] == "system":
        formatted += "## System Message\n\n"
        formatted += "```\n"
        formatted += messages[0]["content"]
        formatted += "\n```\n\n"
        messages = messages[1:]  # Remove system message from further processing
    
    # Process the rest of the messages (user and assistant interactions)
    for i in range(0, len(messages), 2):
        turn_counter += 1
        
        # User message
        if i < len(messages) and messages[i]["role"] == "user":
            formatted += f"## Turn {turn_counter} - USER\n\n"
            
            # Convert any *** Turn X - USER *** patterns to hashtag format
            content = messages[i]["content"]
            content = content.replace("----------------------------------------------------------------------------------------------------", "")
            content = content.replace("*** Turn", "## Turn")
            content = content.replace("USER ***", "USER")
            content = content.replace("ASSISTANT ***", "ASSISTANT")
            
            formatted += "```\n"
            formatted += content
            formatted += "\n```\n\n"
        
        # Assistant message
        if i + 1 < len(messages) and messages[i + 1]["role"] == "assistant":
            formatted += f"## Turn {turn_counter} - ASSISTANT\n\n"
            
            # Convert any *** Turn X - ASSISTANT *** patterns to hashtag format
            content = messages[i + 1]["content"]
            content = content.replace("----------------------------------------------------------------------------------------------------", "")
            content = content.replace("*** Turn", "## Turn")
            content = content.replace("USER ***", "USER")
            content = content.replace("ASSISTANT ***", "ASSISTANT")
            
            formatted += "```\n"
            formatted += content
            formatted += "\n```\n\n"
    
    # Add metadata
    formatted += "---\n\n"
    formatted += "## Metadata\n\n"
    formatted += f"- Resolved: {sample['resolved']}\n"
    
    return formatted

to_format = 50
ds = datasets.load_dataset("SWE-Gym/OpenHands-Verifier-Trajectories", split="train.onpolicy")
true_list = []
false_list = []

for i in ds:
    if i["resolved"] and len(true_list) < to_format:
        true_list.append((i.get("id", f"example_{len(true_list)}"), format(i)))
    elif not i["resolved"] and len(false_list) < to_format:
        false_list.append((i.get("id", f"example_{len(false_list)}"), format(i)))
    
    if len(true_list) >= to_format and len(false_list) >= to_format:
        break

# Create markdown files for each trajectory and save them in folders
def save_trajectories(trajectories, folder_name):
    # Create output directory
    output_dir = Path(f"formatted_trajectories/{folder_name}")
    output_dir.mkdir(parents=True, exist_ok=True)
    
    # Save each trajectory as a markdown file
    for traj_id, content in trajectories:
        # Clean the ID to make it a valid filename
        clean_id = "".join(c if c.isalnum() or c in "._- " else "_" for c in str(traj_id))
        file_path = output_dir / f"{clean_id}.md"
        
        with open(file_path, "w") as f:
            f.write(content)
        
        print(f"Saved: {file_path}")

# Save the formatted trajectories
save_trajectories(true_list, "resolved")
save_trajectories(false_list, "unresolved")

print(f"Formatted {len(true_list)} resolved and {len(false_list)} unresolved trajectories")