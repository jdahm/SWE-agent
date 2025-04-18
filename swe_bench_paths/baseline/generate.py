import argparse
import ast
import json
import logging
import subprocess

from parse_patch import get_patch_functions

def prog_get_fn_lineno(file_name, fn_line):
    with open(file_name, "r") as f:
        lines = f.readlines()
    last_line = len(lines)
    # Ensure that we have the first line of the function
    first_line = None
    if not "@" in lines[fn_line-1] and not "def " in lines[fn_line-1]:
        for i in range(fn_line, 1, -1):
            print(i-1, lines[i-1])
            if "def " in lines[i-1]:
                first_line = i
                break
    else:
        first_line = fn_line
    # Means did not find any start to the function (usually because use default __init__ of class)
    if first_line is None:
        return None,  None
    # Find last line of the function
    triple_quote = False # flag for triple quote sections
    started_body = False # flag for whether have entered body of fn
    for i in range(first_line-1, len(lines)):
        line = lines[i]
        triple_quote_ct = line.count('"""') + line.count("'''")
        triple_quote = not triple_quote if triple_quote_ct == 1 else triple_quote
        if i == first_line-1:
            # If its the start of the function, then save the indentation
            start_indentation_level = len(line) - len(line.lstrip())
        elif start_indentation_level < len(line) - len(line.lstrip()):
            started_body = True
        elif start_indentation_level >= len(line) - len(line.lstrip()):
            # Do not consider indentation of blank lines, commented lines, or triple quotes
            # Do not consider if have not seen at least one indented block (started function)
            if line.strip() == "" or line.startswith("#") or \
                triple_quote or (triple_quote_ct == 1 and not triple_quote) or not started_body :
                continue
            else:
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
        print(file, lineno, _)
        if file not in output:
            output[file] = set()
        # Try to get file set
        try:
            first_line, last_line = ast_get_fn_lineno(file, int(lineno))
            print("Used AST to to create file set")
        except AttributeError:
            first_line, last_line = prog_get_fn_lineno(file, int(lineno))
            print("Used custom function to create file set")
        except Exception as e:
            raise(e)
        if first_line is None or last_line is None:
            first_line, last_line = prog_get_fn_lineno(file, int(lineno))
            print("Used custom file parser to create file set")  
        # Will fail if prog_get_fn_lineno also fails to produce non-None line ranges
        if not first_line is None and not last_line is None:
            output[file].add((first_line, last_line))
    return output

def remove_file_set_overlap(set1, set2):
    """
    Removes overlapping line ranges from set2 in place.
    """
    files_to_remove = []
    for file in set1:
        if file in set2:
            for line_range in set1[file]:
                if line_range in set2[file]:
                    set2[file].remove(line_range)
                    if len(set2[file]) == 0:
                        files_to_remove.append(file)
    for file in files_to_remove:
        set2.pop(file)

def indent_code_block(code, indent):
    """
    Add indent to each line of code, where the code is a list with each
    element representing one line.
    """
    updated_code = []
    disable_indent = False
    for line in code:
        if not disable_indent:
            line = indent + line
        # If there is one triple quote, then its either
        # starting or ending so flip the state.
        if line.count('"""') + line.count("'''") == 1:
            disable_indent = not disable_indent
        updated_code.append(line)
    return updated_code

if __name__ == "__main__":
    logging.basicConfig(format='%(asctime)s %(levelname)s:%(message)s', datefmt='%m/%d/%Y %H:%M:%S', level=logging.INFO)
    parser = argparse.ArgumentParser()
    parser.add_argument('-f', '--file')
    parser.add_argument('-id', '--id')
    args = parser.parse_args()
    
    # Get all functions in the ground truth patch (all functions with bugs)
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

        # Add new code to original reproduction script.
        # Disable indents when a triple quote is identified so that no reproduction
        # code string is corrupted.
        updated_lines = indent_code_block(code=lines, indent="    ")
        updated_lines = prepend_code + updated_lines + append_code
        with open("reproduce.py", "w") as f:
            f.writelines(updated_lines)
        # This will save call paths into results.jsonl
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
    remove_file_set_overlap(ground_truth, indirect_ground_truth)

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