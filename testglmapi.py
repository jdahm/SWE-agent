#!/usr/bin/env python3
"""
Multi-turn coding conversation with JSON output saved for each turn.
Generates realistic coding task responses with reasoning_content preserved.
"""

import litellm
import json
import os

API_KEY = "73d5bf8dd3ec4868b46e7fcf6868b540.YqpYexjj1zy7Qjk4"
BASE_URL = "https://api.z.ai/api/coding/paas/v4"

print("Starting multi-turn coding conversation...")
print("=" * 80)

messages = []
turn_outputs = []

# ============================================================================
# TURN 1: Code Review Request
# ============================================================================
print("\nTURN 1: Code Review Request")
print("-" * 80)

code = """
def calculate_average(numbers):
    total = 0
    for i in range(len(numbers)):
        total += numbers[i]
    return total / len(numbers)

def find_max(numbers):
    max_val = numbers[0]
    for num in numbers:
        if num > max_val:
            max_val = num
    return max_val
"""

turn1_prompt = f"""Review this Python code and identify any bugs, issues, or improvements:

```python
{code}
```

Focus on: edge cases, potential errors, and code quality."""

messages.append({"role": "user", "content": turn1_prompt})

response1 = litellm.completion(
    model="openai/glm-4.6",
    api_base=BASE_URL,
    api_key=API_KEY,
    messages=messages,
    max_tokens=2000
)

response1_dict = response1.model_dump()
msg1 = response1_dict['choices'][0]['message']

# Save Turn 1 with full context
turn1_data = {
    "turn": 1,
    "input_messages": messages.copy(),  # Conversation history BEFORE this turn
    "response": response1_dict
}
with open("turn1_code_review.json", 'w') as f:
    json.dump(turn1_data, f, indent=2)

print(f"✅ Saved: turn1_code_review.json")
print(f"   Input messages: {len(messages)} messages")
print(f"   Content: {len(msg1.get('content', ''))} chars")
print(f"   Reasoning: {len(msg1.get('reasoning_content', ''))} chars")

messages.append({"role": "assistant", "content": msg1['content']})
turn_outputs.append({"turn": 1, "file": "turn1_code_review.json"})

# ============================================================================
# TURN 2: Fix a Specific Bug
# ============================================================================
print("\nTURN 2: Fix Specific Bug")
print("-" * 80)

turn2_prompt = """You mentioned the empty list issue. Please write the corrected version of the calculate_average function with proper error handling."""

messages.append({"role": "user", "content": turn2_prompt})

response2 = litellm.completion(
    model="openai/glm-4.6",
    api_base=BASE_URL,
    api_key=API_KEY,
    messages=messages,
    max_tokens=2000
)

response2_dict = response2.model_dump()
msg2 = response2_dict['choices'][0]['message']

# Save Turn 2 with full context
turn2_data = {
    "turn": 2,
    "input_messages": messages.copy(),  # Now includes Turn 1 conversation
    "response": response2_dict
}
with open("turn2_bug_fix.json", 'w') as f:
    json.dump(turn2_data, f, indent=2)

print(f"✅ Saved: turn2_bug_fix.json")
print(f"   Input messages: {len(messages)} messages")
print(f"   Content: {len(msg2.get('content', ''))} chars")
print(f"   Reasoning: {len(msg2.get('reasoning_content', ''))} chars")

messages.append({"role": "assistant", "content": msg2['content']})
turn_outputs.append({"turn": 2, "file": "turn2_bug_fix.json"})

# ============================================================================
# TURN 3: Write Unit Tests
# ============================================================================
print("\nTURN 3: Write Unit Tests")
print("-" * 80)

turn3_prompt = """Now write pytest unit tests for the corrected calculate_average function. Include tests for:
1. Normal case with positive numbers
2. Empty list
3. Single element
4. Negative numbers
5. Zero values"""

messages.append({"role": "user", "content": turn3_prompt})

response3 = litellm.completion(
    model="openai/glm-4.6",
    api_base=BASE_URL,
    api_key=API_KEY,
    messages=messages,
    max_tokens=2000
)

response3_dict = response3.model_dump()
msg3 = response3_dict['choices'][0]['message']

# Save Turn 3
with open("turn3_unit_tests.json", 'w') as f:
    json.dump(response3_dict, f, indent=2)

print(f"✅ Saved: turn3_unit_tests.json")
print(f"   Content: {len(msg3.get('content', ''))} chars")
print(f"   Reasoning: {len(msg3.get('reasoning_content', ''))} chars")

messages.append({"role": "assistant", "content": msg3['content']})
turn_outputs.append({"turn": 3, "file": "turn3_unit_tests.json"})

# ============================================================================
# TURN 4: Refactor for Performance
# ============================================================================
print("\nTURN 4: Refactor for Performance")
print("-" * 80)

turn4_prompt = """How can we optimize these functions for better performance when dealing with large lists (1M+ elements)? Suggest improvements and rewrite the functions."""

messages.append({"role": "user", "content": turn4_prompt})

response4 = litellm.completion(
    model="openai/glm-4.6",
    api_base=BASE_URL,
    api_key=API_KEY,
    messages=messages,
    max_tokens=2000
)

response4_dict = response4.model_dump()
msg4 = response4_dict['choices'][0]['message']

# Save Turn 4
with open("turn4_optimization.json", 'w') as f:
    json.dump(response4_dict, f, indent=2)

print(f"✅ Saved: turn4_optimization.json")
print(f"   Content: {len(msg4.get('content', ''))} chars")
print(f"   Reasoning: {len(msg4.get('reasoning_content', ''))} chars")

messages.append({"role": "assistant", "content": msg4['content']})
turn_outputs.append({"turn": 4, "file": "turn4_optimization.json"})

# ============================================================================
# TURN 5: Add Type Hints and Docstrings
# ============================================================================
print("\nTURN 5: Add Type Hints and Docstrings")
print("-" * 80)

turn5_prompt = """Add proper type hints and comprehensive docstrings to both functions following Python best practices (PEP 257)."""

messages.append({"role": "user", "content": turn5_prompt})

response5 = litellm.completion(
    model="openai/glm-4.6",
    api_base=BASE_URL,
    api_key=API_KEY,
    messages=messages,
    max_tokens=2000
)

response5_dict = response5.model_dump()
msg5 = response5_dict['choices'][0]['message']

# Save Turn 5
with open("turn5_documentation.json", 'w') as f:
    json.dump(response5_dict, f, indent=2)

print(f"✅ Saved: turn5_documentation.json")
print(f"   Content: {len(msg5.get('content', ''))} chars")
print(f"   Reasoning: {len(msg5.get('reasoning_content', ''))} chars")

turn_outputs.append({"turn": 5, "file": "turn5_documentation.json"})

# ============================================================================
# Summary
# ============================================================================
print("\n" + "=" * 80)
print("MULTI-TURN CODING CONVERSATION COMPLETE")
print("=" * 80)

print(f"\nGenerated {len(turn_outputs)} JSON files:")
for output in turn_outputs:
    print(f"  Turn {output['turn']}: {output['file']}")

# Save summary
summary = {
    "conversation_type": "multi-turn coding task",
    "total_turns": len(turn_outputs),
    "model": "openai/glm-4.6",
    "endpoint": BASE_URL,
    "turns": []
}

for i, (output, response_dict) in enumerate(zip(turn_outputs, [response1_dict, response2_dict, response3_dict, response4_dict, response5_dict]), 1):
    msg = response_dict['choices'][0]['message']
    summary["turns"].append({
        "turn": i,
        "file": output["file"],
        "has_content": bool(msg.get('content')),
        "has_reasoning": bool(msg.get('reasoning_content')),
        "content_length": len(msg.get('content', '')),
        "reasoning_length": len(msg.get('reasoning_content', '')),
        "tokens": response_dict['usage']['completion_tokens'],
        "finish_reason": response_dict['choices'][0]['finish_reason']
    })

with open("multiturn_summary.json", 'w') as f:
    json.dump(summary, f, indent=2)

print(f"\n✅ Summary saved: multiturn_summary.json")

print("\n" + "=" * 80)
print("All files saved in current directory")
print("=" * 80)