import asyncio
from anthropic import AsyncAnthropic
import time
import re
import litellm
import os
from litellm import completion

# litellm._turn_on_debug()

messages = [{
    "role": "system",
    "content": "You are a helpful assistant that can interact with a computer to solve tasks."
  },
  {
    "role": "user",
    "content": [
      {
        "type": "text",
        "text": "<uploaded_files>\n/testbed\n</uploaded_files>\nI've uploaded a python code repository in the directory /testbed. Consider the following PR description:\n\n<pr_description>\nfloat16 quantities get upgraded to float64 automatically\nWhen trying to create a `Quantity` from a `np.float16` (not something I actually intended to do, I was experimenting while investigating other issue) it gets upgraded automatically to `np.float64`, which is something that does not happen with other float types:\n\n```\nIn [73]: np.float16(1)\nOut[73]: 1.0\n\nIn [74]: (np.float16(1) * u.km)\nOut[74]: <Quantity 1. km>\n\nIn [75]: (np.float16(1) * u.km).dtype\nOut[75]: dtype('float64')\n```\n\nHowever:\n\n```\nIn [76]: (np.float32(1) * u.km).dtype\nOut[76]: dtype('float32')\n\nIn [77]: (np.float64(1) * u.km).dtype\nOut[77]: dtype('float64')\n\nIn [78]: (np.float128(1) * u.km).dtype\nOut[78]: dtype('float128')\n\nIn [79]: (np.float(1) * u.km).dtype\nOut[79]: dtype('float64')\n\nIn [80]: (np.float_(1) * u.km).dtype\nOut[80]: dtype('float64')\n```\n\nSomewhat related: #6389\n\n</pr_description>\n\nCan you help me implement the necessary changes to the repository so that the requirements specified in the <pr_description> are met?\nI've already taken care of all changes to any of the test files described in the <pr_description>. This means you DON'T have to modify the testing logic or any of the tests in any way!\nYour task is to make the minimal changes to non-tests files in the /testbed directory to ensure the <pr_description> is satisfied.\nFollow these steps to resolve the issue:\n1. As a first step, it might be a good idea to find and read code relevant to the <pr_description>\n2. Create a script to reproduce the error and execute it with `python <filename.py>` using the bash tool, to confirm the error\n3. Edit the sourcecode of the repo to resolve the issue\n4. Rerun your reproduce script and confirm that the error is fixed!\n5. Think about edgecases and make sure your fix handles them as well\nYour thinking should be thorough and so it's fine if it's very long.",
        "cache_control": {
          "type": "ephemeral"
        }
      }
    ]
  }
]

tools = [
  {
    "type": "function",
    "function": {
      "name": "bash",
      "description": "runs the given command directly in bash",
      "parameters": {
        "type": "object",
        "properties": {
          "command": {
            "type": "string",
            "description": "The bash command to execute."
          }
        },
        "required": ["command"]
      }
    }
  },
  {
    "type": "function",
    "function": {
      "name": "str_replace_editor",
      "description": "Custom editing tool for viewing, creating and editing files * State is persistent across command calls and discussions with the user * If `path` is a file, `view` displays the result of applying `cat -n`. If `path` is a directory, `view` lists non-hidden files and directories up to 2 levels deep * The `create` command cannot be used if the specified `path` already exists as a file * If a `command` generates a long output, it will be truncated and marked with `<response clipped>` * The `undo_edit` command will revert the last edit made to the file at `path`\nNotes for using the `str_replace` command: * The `old_str` parameter should match EXACTLY one or more consecutive lines from the original file. Be mindful of whitespaces! * If the `old_str` parameter is not unique in the file, the replacement will not be performed. Make sure to include enough context in `old_str` to make it unique * The `new_str` parameter should contain the edited lines that should replace the `old_str`\n",
      "parameters": {
        "type": "object",
        "properties": {
          "command": {
            "type": "string",
            "description": "The commands to run. Allowed options are: `view`, `create`, `str_replace`, `insert`, `undo_edit`.",
            "enum": ["view", "create", "str_replace", "insert", "undo_edit"]
          },
          "path": {
            "type": "string",
            "description": "Absolute path to file or directory, e.g. `/testbed/file.py` or `/testbed`."
          },
          "file_text": {
            "type": "string",
            "description": "Required parameter of `create` command, with the content of the file to be created."
          },
          "old_str": {
            "type": "string",
            "description": "Required parameter of `str_replace` command containing the string in `path` to replace."
          },
          "new_str": {
            "type": "string",
            "description": "Optional parameter of `str_replace` command containing the new string (if not given, no string will be added). Required parameter of `insert` command containing the string to insert."
          },
          "insert_line": {
            "type": "integer",
            "description": "Required parameter of `insert` command. The `new_str` will be inserted AFTER the line `insert_line` of `path`."
          },
          "view_range": {
            "type": "array",
            "description": "Optional parameter of `view` command when `path` points to a file. If none is given, the full file is shown. If provided, the file will be shown in the indicated line number range, e.g. [11, 12] will show lines 11 and 12. Indexing at 1 to start. Setting `[start_line, -1]` shows all lines from `start_line` to the end of the file.",
            "items": { "type": "integer" }
          }
        },
        "required": ["command", "path"]
      }
    }
  },
  {
    "type": "function",
    "function": {
      "name": "submit",
      "description": "submits the current file",
      "parameters": {
        "type": "object",
        "properties": {},
        "required": []
      }
    }
  }
]


def test_server(model_name, api_base):
    while True:
        try:
            print(f"Test query: {api_base} {model_name}")
            response = completion(
                model=model_name,  # use the actual name your vLLM model exposes
                messages=messages,
                api_base=api_base,
                api_key=os.getenv("ANTHROPIC_API_KEY"),  # fake key, but required by litellm)
                temperature=0.0,
                tools=tools
            )
            print(response)
            print(response.choices[0].message.content)
            print("Verified!")
            break
        except Exception as e:
            print(e)
            time.sleep(30)

# asyncio.run(async_query("http://98.81.123.66:8080")) # WORKS
test_server("anthropic/glm-4.6", "http://98.81.123.66:8080") # DOES NOT WORK
# test_server("anthropic/claude-sonnet-4-5-20250929", "") # WORKS