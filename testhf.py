import torch
from transformers import AutoTokenizer, AutoModelForCausalLM

# 1. DEFINE THE LOCAL MODEL PATH
# ------------------------------------
# This is the directory where your model files (e.g., config.json, pytorch_model.bin) are saved.
model_path = "/weka/oe-adapt-default/ethans/llm-weights/Qwen3-8B-axolotl-sample1"

# 2. LOAD TOKENIZER AND MODEL
# ------------------------------------
print(f"Loading model from: {model_path}")
try:
    # AutoTokenizer and AutoModel will automatically find the necessary files in the directory.
    tokenizer = AutoTokenizer.from_pretrained(model_path)
    model = AutoModelForCausalLM.from_pretrained(model_path).to("cuda")
    print("✅ Model and tokenizer loaded successfully!")
except OSError:
    print(f"❌ Error: No model found at '{model_path}'.")
    print("Please make sure the path is correct and you have saved a model there.")
    exit()

# Ensure the tokenizer has a padding token for generation
if tokenizer.pad_token is None:
    tokenizer.pad_token = tokenizer.eos_token
    
# 3. PREPARE THE INPUT TEXT
# ------------------------------------
input_text = """<|im_start|>system\nYou are a helpful assistant that can interact with a computer to solve tasks.<|im_end|>\n<|im_start|>user\n<uploaded_files>\n/testbed\n</uploaded_files>\nI\'ve uploaded a python code repository in the directory /testbed. Consider the following PR description:\n\n<pr_description>\nManagementUtility instantiates CommandParser without passing already-computed prog argument\nDescription\n\t\nManagementUtility \u200bgoes to the trouble to parse the program name from the argv it\'s passed rather than from sys.argv: \n\tdef __init__(self, argv=None):\n\t\tself.argv = argv or sys.argv[:]\n\t\tself.prog_name = os.path.basename(self.argv[0])\n\t\tif self.prog_name == \'__main__.py\':\n\t\t\tself.prog_name = \'python -m django\'\nBut then when it needs to parse --pythonpath and --settings, it \u200buses the program name from sys.argv: \n\t\tparser = CommandParser(usage=\'%(prog)s subcommand [options] [args]\', add_help=False, allow_abbrev=False)\nAbove "%(prog)s" \u200brefers to sys.argv[0]. Instead, it should refer to self.prog_name. This can fixed as follows:\n\t\tparser = CommandParser(\n\t\t\tprog=self.prog_name,\n\t\t\tusage=\'%(prog)s subcommand [options] [args]\',\n\t\t\tadd_help=False,\n\t\t\tallow_abbrev=False)\nI\'m aware that execute_from_command_line is a private API, but it\'d be really convenient for me if it worked properly in my weird embedded environment where sys.argv[0] is \u200bincorrectly None. If passing my own argv to execute_from_command_line avoided all the ensuing exceptions, I wouldn\'t have to modify sys.argv[0] globally as I\'m doing in the meantime.\n\n</pr_description>\n\nCan you help me implement the necessary changes to the repository so that the requirements specified in the <pr_description> are met?\nI\'ve already taken care of all changes to any of the test files described in the <pr_description>. This means you DON\'T have to modify the testing logic or any of the tests in any way!\nYour task is to make the minimal changes to non-tests files in the /testbed directory to ensure the <pr_description> is satisfied.\nFollow these steps to resolve the issue:\n1. As a first step, it might be a good idea to find and read code relevant to the <pr_description>\n2. Create a script to reproduce the error and execute it with `python <filename.py>` using the bash tool, to confirm the error\n3. Edit the sourcecode of the repo to resolve the issue\n4. Rerun your reproduce script and confirm that the error is fixed!\n5. Think about edgecases and make sure your fix handles them as well\nYour thinking should be thorough and so it\'s fine if it\'s very long.<|im_end|>\n<|im_start|>assistant\n<think>\nOkay, let me recap what I did. The user wanted to fix an issue in their Django-like code where the ManagementUtility wasn\'t using the computed prog_name when creating the CommandParser. I located the relevant code, modified the CommandParser initialization to include prog=self.prog_name, and created a test script to verify the fix. The test script worked as expected.\n\nNow, the user is asking for exactly one function call. Since the problem is resolved, I should submit the changes. The correct command here is `submit`. I need to make sure I don\'t use any other commands or formats. So, the final step is to run the submit command.\n</think>\n\nsubmit<|im_end|>\n<|im_start|>user\nYour last output did not use any tool calls!\nPlease make sure your output includes exactly _ONE_ function call!\nYou must invoke the function directly using the function call format.\nYou cannot invoke commands with ```, you have to use the function call format.\nIf you think you have already resolved the issue, please submit your changes by running the `submit` command.\nIf you think you cannot solve the problem, please run `exit_forfeit` (if available) or `submit`.\nElse, please continue with a new tool call!<|im_end|>\n<|im_start|>assistant\n"""
print(f"\nInput prompt: '{input_text}'")

# Tokenize the input text, converting it into a format the model understands (input IDs)
# `return_tensors="pt"` returns PyTorch tensors.
inputs = tokenizer(input_text, return_tensors="pt").to("cuda")

# 4. RUN THE MODEL (GENERATE OUTPUT)
# ------------------------------------
# The `generate` method creates new token IDs based on the input.
# `max_new_tokens` controls how many new tokens to generate.
print("\nGenerating output...")
outputs = model.generate(
    **inputs, 
    max_new_tokens=500, 
    pad_token_id=tokenizer.pad_token_id
)

# 5. DECODE THE OUTPUT
# ------------------------------------
# `decode` converts the token IDs back to a human-readable string.
# `skip_special_tokens=True` removes tokens like [EOS], [PAD], etc.
decoded_text = tokenizer.decode(outputs[0], skip_special_tokens=False)

print("\n--- Generated Text ---")
print(decoded_text)
print("----------------------")