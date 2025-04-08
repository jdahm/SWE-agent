import argparse
import json
import logging
import os
import subprocess

from parse_patch import get_patch_functions

def get_end_lineno(file_name, fn_line):
    with open(file_name, "r") as f:
        lines = f.readlines()
    final_line = len(lines)
    for i in range(fn_line-1, len(lines)):
        line = lines[i]
        if i == fn_line-1:
            indentation_level = len(line) - len(line.lstrip())
        elif indentation_level >= len(line) - len(line.lstrip()):
            # Exit once at indentation matching start of function
            # We add one to account for mismatch between index and 
            # line number
            final_line = i + 1
            break
    return final_line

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
                       "results = {'paths': finder.paths, 'error': str(err)}\n",
                       f"results['fn'] = '{fn}'\n",
                       "f = open('results.jsonl', 'a')\n",
                       "f.write(json.dumps(results) + '\\n')\n",
                       "f.close()"]
        # pytest requires running from code
        if "pytest" in args.id:
            prepend_code = ["import pytest\n"] + prepend_code
            if args.id in ["pytest-dev__pytest-5103", "pytest-dev__pytest-7220", "pytest-dev__pytest-8906", "pytest-dev__pytest-9359", "pytest-dev__pytest-11143", "pytest-dev__pytest-7490"]:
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
            for path in result_json["paths"]:
                all_fns.update(set(path))
    # Restore original code (useful for interactive session)
    with open("reproduce.py", "w") as f:
        f.writelines(lines)

    # Get line numbers
    ground_truth = {}
    for fn in all_fns:
        file, lineno, func = fn.split("::")
        if file not in ground_truth:
            ground_truth[file] = set() # We use a set because two children can reference same parent function
        final_line = str(get_end_lineno(file, int(lineno)))
        ground_truth[file].add((lineno, final_line))

    # Save ground truth
    with open("ground_truth.json", "w") as f:
        for file in ground_truth:
            ground_truth[file] = list(ground_truth[file])
        json.dump(ground_truth, f)
    print(ground_truth)