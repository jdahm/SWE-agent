import torch
from transformers import AutoTokenizer, AutoModelForCausalLM

# 1. DEFINE THE LOCAL MODEL PATH
# ------------------------------------
# This is the directory where your model files (e.g., config.json, pytorch_model.bin) are saved.
model_path = "/weka/oe-adapt-default/ethans/llm-weights/Mistral-Small-3.1-24B-Instruct-2503"

# 2. LOAD TOKENIZER AND MODEL
# ------------------------------------
print(f"Loading model from: {model_path}")
try:
    # AutoTokenizer and AutoModel will automatically find the necessary files in the directory.
    tokenizer = AutoTokenizer.from_pretrained(model_path)
    print(tokenizer.chat_template)
    # model = AutoModelForCausalLM.from_pretrained(model_path).to("cuda")
    print("✅ Model and tokenizer loaded successfully!")
except OSError:
    print(f"❌ Error: No model found at '{model_path}'.")
    print("Please make sure the path is correct and you have saved a model there.")
    exit()

# # Ensure the tokenizer has a padding token for generation
# if tokenizer.pad_token is None:
#     tokenizer.pad_token = tokenizer.eos_token
    
# # 3. PREPARE THE INPUT TEXT
# # ------------------------------------
# input_text = """You are a helpful assistant that can interact with a computer to solve tasks.\n\n# Tools\n\nYou may call one or more functions to assist with the user query.\n\nYou are provided with function signatures within <tools></tools> XML tags:\n<tools>\n{"type": "function", "function": {"name": "bash", "description": "runs the given command directly in bash", "parameters": {"type": "object", "properties": {"command": {"type": "string", "description": "The bash command to execute."}}, "required": ["command"]}}}\n{"type": "function", "function": {"name": "str_replace_editor", "description": "Custom editing tool for viewing, creating and editing files * State is persistent across command calls and discussions with the user * If `path` is a file, `view` displays the result of applying `cat -n`. If `path` is a directory, `view` lists non-hidden files and directories up to 2 levels deep * The `create` command cannot be used if the specified `path` already exists as a file * If a `command` generates a long output, it will be truncated and marked with `<response clipped>` * The `undo_edit` command will revert the last edit made to the file at `path`\\nNotes for using the `str_replace` command: * The `old_str` parameter should match EXACTLY one or more consecutive lines from the original file. Be mindful of whitespaces! * If the `old_str` parameter is not unique in the file, the replacement will not be performed. Make sure to include enough context in `old_str` to make it unique * The `new_str` parameter should contain the edited lines that should replace the `old_str`\\n", "parameters": {"type": "object", "properties": {"command": {"type": "string", "description": "The commands to run. Allowed options are: `view`, `create`, `str_replace`, `insert`, `undo_edit`.", "enum": ["view", "create", "str_replace", "insert", "undo_edit"]}, "path": {"type": "string", "description": "Absolute path to file or directory, e.g. `/testbed/file.py` or `/testbed`."}, "file_text": {"type": "string", "description": "Required parameter of `create` command, with the content of the file to be created."}, "old_str": {"type": "string", "description": "Required parameter of `str_replace` command containing the string in `path` to replace."}, "new_str": {"type": "string", "description": "Optional parameter of `str_replace` command containing the new string (if not given, no string will be added). Required parameter of `insert` command containing the string to insert."}, "insert_line": {"type": "integer", "description": "Required parameter of `insert` command. The `new_str` will be inserted AFTER the line `insert_line` of `path`."}, "view_range": {"type": "array", "description": "Optional parameter of `view` command when `path` points to a file. If none is given, the full file is shown. If provided, the file will be shown in the indicated line number range, e.g. [11, 12] will show lines 11 and 12. Indexing at 1 to start. Setting `[start_line, -1]` shows all lines from `start_line` to the end of the file.", "items": {"type": "integer"}}}, "required": ["command", "path"]}}}\n{"type": "function", "function": {"name": "submit", "description": "submits the current file", "parameters": {"type": "object", "properties": {}, "required": []}}}\n</tools>\n\nFor each function call, return a json object with function name and arguments within <tool_call></tool_call> XML tags:\n<tool_call>\n{"name": <function-name>, "arguments": <args-json-object>}\n</tool_call><|im_end|>\n<|im_start|>user\n<uploaded_files>\n/testbed\n</uploaded_files>\nI\'ve uploaded a python code repository in the directory /testbed. Consider the following PR description:\n\n<pr_description>\nManagementUtility instantiates CommandParser without passing already-computed prog argument\nDescription\n\t\nManagementUtility \u200bgoes to the trouble to parse the program name from the argv it\'s passed rather than from sys.argv: \n\tdef __init__(self, argv=None):\n\t\tself.argv = argv or sys.argv[:]\n\t\tself.prog_name = os.path.basename(self.argv[0])\n\t\tif self.prog_name == \'__main__.py\':\n\t\t\tself.prog_name = \'python -m django\'\nBut then when it needs to parse --pythonpath and --settings, it \u200buses the program name from sys.argv: \n\t\tparser = CommandParser(usage=\'%(prog)s subcommand [options] [args]\', add_help=False, allow_abbrev=False)\nAbove "%(prog)s" \u200brefers to sys.argv[0]. Instead, it should refer to self.prog_name. This can fixed as follows:\n\t\tparser = CommandParser(\n\t\t\tprog=self.prog_name,\n\t\t\tusage=\'%(prog)s subcommand [options] [args]\',\n\t\t\tadd_help=False,\n\t\t\tallow_abbrev=False)\nI\'m aware that execute_from_command_line is a private API, but it\'d be really convenient for me if it worked properly in my weird embedded environment where sys.argv[0] is \u200bincorrectly None. If passing my own argv to execute_from_command_line avoided all the ensuing exceptions, I wouldn\'t have to modify sys.argv[0] globally as I\'m doing in the meantime.\n\n</pr_description>\n\nCan you help me implement the necessary changes to the repository so that the requirements specified in the <pr_description> are met?\nI\'ve already taken care of all changes to any of the test files described in the <pr_description>. This means you DON\'T have to modify the testing logic or any of the tests in any way!\nYour task is to make the minimal changes to non-tests files in the /testbed directory to ensure the <pr_description> is satisfied.\nFollow these steps to resolve the issue:\n1. As a first step, it might be a good idea to find and read code relevant to the <pr_description>\n2. Create a script to reproduce the error and execute it with `python <filename.py>` using the bash tool, to confirm the error\n3. Edit the sourcecode of the repo to resolve the issue\n4. Rerun your reproduce script and confirm that the error is fixed!\n5. Think about edgecases and make sure your fix handles them as well\nYour thinking should be thorough and so it\'s fine if it\'s very long.<|im_end|>\n<|im_start|>assistant\n"""
# print(f"\nInput prompt: '{input_text}'")

# # Tokenize the input text, converting it into a format the model understands (input IDs)
# # `return_tensors="pt"` returns PyTorch tensors.
# inputs = tokenizer(input_text, return_tensors="pt").to("cuda")

# # 4. RUN THE MODEL (GENERATE OUTPUT)
# # ------------------------------------
# # The `generate` method creates new token IDs based on the input.
# # `max_new_tokens` controls how many new tokens to generate.
# print("\nGenerating output...")
# outputs = model.generate(
#     **inputs, 
#     max_new_tokens=500, 
#     pad_token_id=tokenizer.pad_token_id
# )

# 5. DECODE THE OUTPUT
# ------------------------------------
# `decode` converts the token IDs back to a human-readable string.
# `skip_special_tokens=True` removes tokens like [EOS], [PAD], etc.
# decoded_text = tokenizer.decode(outputs[0], skip_special_tokens=False)

# print("\n--- Generated Text ---")
# print(decoded_text)
# print("----------------------")