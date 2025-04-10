import argparse
import ast
import json
import logging
import os
import subprocess

from parse_patch import get_patch_functions

def prog_get_fn_lineno(file_name, fn_line):
    with open(file_name, "r") as f:
        lines = f.readlines()
    last_line = len(lines)
    # Ensure that we have the first line
    if not "@" in lines[fn_line-1] and not "def " in lines[fn_line-1] :
        for i in range(fn_line, 1, -1):
            if "def " in lines[i-1]:
                first_line = i
                break
    else:
        first_line = fn_line
    # Find last line
    disable_indent = False
    for i in range(first_line-1, len(lines)):
        line = lines[i]
        
        # Skip blank lines or commented lines or triple quote sections
        triple_quote_ct = line.count('"""') + line.count("'''")
        if triple_quote_ct == 1:
            disable_indent = not disable_indent
        if line.strip() == "" or line.startswith("#") or disable_indent or (triple_quote_ct == 1 and not disable_indent):
            # We check for 1) blank line 2) comment 3) in middle of triple quote 4) triple quote just ending
            continue
        if i == first_line-1:
            # If its the start of the function, then save the indentation
            start_indentation_level = len(line) - len(line.lstrip())
        elif start_indentation_level >= len(line) - len(line.lstrip()):
            # Exit once at indentation matching start of function
            # We add one to account for mismatch between index and 
            # line number
            last_line = i + 1
            break
    return first_line, last_line

def ast_get_fn_lineno(file_name, fn_line):
    with open(file_name, "r") as f:
        source = f.read()
    tree = ast.parse(source)
    for node in ast.walk(tree):
        if isinstance(node, ast.FunctionDef) and node.lineno <= fn_line and fn_line <= node.end_lineno:
            last_line = max(getattr(n, 'lineno', fn_line) for n in ast.walk(node))
            return node.lineno, last_line
    return None, None

def get_file_set(fn_call_collection):
    """
    Translates collection of function calls to dictionary mapping file names
    to relevant lines of the function calls.
    """
    output = {}
    for fn_call in fn_call_collection:
        file, lineno, _ = fn_call.split("::")
        if file not in output:
            output[file] = set()
        try:
            first_line, last_line = ast_get_fn_lineno(file, int(lineno))
            print("Used AST to to create file set")
        except AttributeError:
            first_line, last_line = prog_get_fn_lineno(file, int(lineno))
            print("Used custom file parser to create file set")
        except Exception as e:
            raise(e)
        if first_line is None or last_line is None:
            first_line, last_line = prog_get_fn_lineno(file, int(lineno))
            print("Used custom file parser to create file set")  
        output[file].add((first_line, last_line))
    return output

if __name__ == "__main__":
    logging.basicConfig(format='%(asctime)s %(levelname)s:%(message)s', datefmt='%m/%d/%Y %H:%M:%S', level=logging.INFO)
    parser = argparse.ArgumentParser()
    parser.add_argument('-f', '--file')
    parser.add_argument('-id', '--id')
    args = parser.parse_args()
    
    # Get all 
    end_func_pairs = get_patch_functions(args.file)
    end_functions = set()
    for cls_name, func_name in end_func_pairs:
        if cls_name is None:
            end_functions.add(func_name)
        else:
            end_functions.add(f'{cls_name}.{func_name}')
    print(end_functions)

    # Find call graphs
    with open("reproduce.py", "r") as f:
        lines = f.readlines()
        if not lines[-1].endswith("\n"):
            lines[-1] = lines[-1] + "\n"
    all_fns = set()
    indirect_fns = set()
    for fn in end_functions:
        # Update reproduction code to add tracer
        prepend_code = ["import json\n",
                        "import sys\n",
                        "from trace_calls import CallPathFinder\n",
                        f"finder = CallPathFinder(target_end='{fn}', white_list='{args.id.split('__')[0]}')\n",
                        "sys.settrace(finder.trace_function)\n",
                        "err = None\n",
                        "try:\n"]
        append_code = ["except Exception as ex:\n",
                       "    err = ex\n"
                       "    print(ex)\n", 
                       "sys.settrace(None)\n",
                       "results = {'paths': finder.paths, 'indirect_fns': finder.saved_indirect_calls, 'error': str(err)}\n",
                       f"results['fn'] = '{fn}'\n",
                       "f = open('results.jsonl', 'a')\n",
                       "f.write(json.dumps(results) + '\\n')\n",
                       "f.close()"]
        # pytest requires running from code
        if "pytest" in args.id:
            prepend_code = ["import pytest\n"] + prepend_code
            if args.id in ["pytest-dev__pytest-5103", "pytest-dev__pytest-7220", "pytest-dev__pytest-7373",
                           "pytest-dev__pytest-8906", "pytest-dev__pytest-9359", 
                           "pytest-dev__pytest-11143", "pytest-dev__pytest-7490"]:
                append_code = ["    pytest.main(['reproduce.py', '-v'])\n"] + append_code
            elif args.id in ["pytest-dev__pytest-7432"]:
                append_code = ["    pytest.main(['reproduce.py', '-rs', '-runxfail'])\n"] + append_code
            elif args.id in ["pytest-dev__pytest-5692"]:
                append_code = ["    pytest.main(['reproduce.py', '-v', '--junitxml=report.xml'])\n"] + append_code
            elif args.id in ["pytest-dev__pytest-5221"]:
                append_code = ["    pytest.main(['reproduce.py', '--fixtures'])\n"] + append_code
        # Change so that if the reproduction code writes code
        # in triple quotes on multiple lines, this will not mess up the indentation
        # inside the code text. Does this by disabling indents when a triple quote is identified.
        updated_lines = []
        disable_indent = False
        for line in lines:
            if not disable_indent:
                line = "    " + line
            triple_quote_ct = line.count('"""') + line.count("'''")
            if triple_quote_ct == 1:
                disable_indent = not disable_indent
            updated_lines.append(line)

        updated_lines = prepend_code + updated_lines + append_code
        with open("reproduce.py", "w") as f:
            f.writelines(updated_lines)
        subprocess.run(["python", "reproduce.py"])

    # Join all relevant functions
    with open("results.jsonl", "r") as f:
        results = f.readlines()
        for result in results:
            result_json = json.loads(result.strip())
            # Add functions from full paths
            for path in result_json["paths"]:
                all_fns.update(set(path))
            # Add functions from list of recent calls
            for fn_list in result_json["indirect_fns"]:
                indirect_fns.update(set(fn_list))
    # Restore original code (useful for interactive session)
    with open("reproduce.py", "w") as f:
        f.writelines(lines)


    # Get files and accessed line numbers
    ground_truth = get_file_set(all_fns)
    indirect_ground_truth = get_file_set(indirect_fns)
    for file in ground_truth:
        if file in indirect_ground_truth:
            for line_range in ground_truth[file]:
                if line_range in indirect_ground_truth[file]:
                    indirect_ground_truth[file].remove(line_range)
    for file in list(indirect_ground_truth.keys()):
        if len(indirect_ground_truth[file]) == 0:
            indirect_ground_truth.pop(file)

    # Save ground truth
    with open("ground_truth.jsonl", "w") as f:
        for file in ground_truth:
            ground_truth[file] = list(ground_truth[file])
        f.write(json.dumps({"status": "direct", "data": ground_truth}) + "\n")
        for file in indirect_ground_truth:
            indirect_ground_truth[file] = list(indirect_ground_truth[file])
        f.write(json.dumps({"status": "indirect", "data": indirect_ground_truth}) + "\n")
    print(ground_truth)
    print(indirect_ground_truth)