import logging
import os
import re

# Case 1: One @@ is in import or something with no function
# Case 2: Multiple fns in a single @@
# Case 3: Multiple files
# Case 4: Function does not belong to class

def get_removed_lines_with_line_numbers(patch_path):
    rm_lines_by_file = {}
    current_file = None
    current_line_number = None
    in_hunk = False

    with open(patch_path) as f:
        for line in f:
            # Mark the current file
            if line.startswith('--- a/'):
                current_file = line.strip().split('--- a/')[-1]
                if current_file not in rm_lines_by_file:
                    rm_lines_by_file[current_file] = []
            # Mark start of hunk (reset line count)
            elif line.startswith('@@'):
                # Searches for +{start_line}, {number of lines in hunk}
                match = re.search(r'\-(\d+)(?:,(\d+))?', line)
                if match:
                    current_line_number = int(match.group(1))
                    in_hunk = True
            # Look for edited lines and mark them
            elif in_hunk:
                if line.startswith('-') and not line.startswith('---'):
                    rm_lines_by_file[current_file].append((current_line_number, line[1:].rstrip()))
                    current_line_number += 1
                elif line.startswith('+') and not line.startswith('+++'):
                    # deletion line — doesn't affect current_line_number
                    pass
                else:
                    # context line: both old and new line numbers increment
                    current_line_number += 1
    return rm_lines_by_file

def get_added_lines_with_line_numbers(patch_path):
    added_lines_by_file = {}
    current_file = None
    current_line_number = None
    in_hunk = False

    with open(patch_path) as f:
        for line in f:
            # Mark the current file
            if line.startswith('+++ b/'):
                current_file = line.strip().split('+++ b/')[-1]
                if current_file not in added_lines_by_file:
                    added_lines_by_file[current_file] = []
            # Mark start of hunk (reset line count)
            elif line.startswith('@@'):
                # Searches for +{start_line}, {number of lines in hunk}
                match = re.search(r'\+(\d+)(?:,(\d+))?', line)
                if match:
                    current_line_number = int(match.group(1))
                    in_hunk = True
            # Look for edited lines and mark them
            elif in_hunk:
                if line.startswith('+') and not line.startswith('+++'):
                    added_lines_by_file[current_file].append((current_line_number, line[1:].rstrip()))
                    current_line_number += 1
                elif line.startswith('-') and not line.startswith('---'):
                    # deletion line — doesn't affect current_line_number
                    pass
                else:
                    # context line: both old and new line numbers increment
                    current_line_number += 1
    return added_lines_by_file

def find_enclosing_function_and_class(file_path, changed_line):
    with open(file_path, 'r') as f:
        lines = f.readlines()
    func_name = None
    class_name = None
    # Shift down one index because line number = index + 1
    for i in range(changed_line-1, -1, -1):
        line = lines[i].strip()
        # Found a function
        if re.match(r'^def\s+\w+', line):
            func_name = re.findall(r'def\s+(\w+)', line)[0]
            func_indent = len(lines[i]) - len(lines[i].lstrip())
            # Now find class with lower indentation
            for j in range(i - 1, -1, -1):
                if 'class ' in lines[j]:
                    class_indent = len(lines[j]) - len(lines[j].lstrip())
                    if class_indent < func_indent:
                        class_name = re.findall(r'class\s+(\w+)', lines[j].strip())[0]
                        break
            break
    return func_name, class_name

def analyze_patch(patch_file, prefix="-"):
    repo_path = os.path.split(patch_file)[0]
    # Need to handle these separately. Removals in patch can only be found by
    # looking at original codebase. Additions can only be found by looking at
    # codebase after applying the patch
    if prefix == "-":
        logging.info(f'Analyzing patch in original code...')
        changed_files = get_removed_lines_with_line_numbers(patch_file)
    elif prefix == "+":
        logging.info('Analyzing patch in patched code...')
        changed_files = get_added_lines_with_line_numbers(patch_file)
    else:
        raise RuntimeError("Invalid prefix")
    edits = set()

    for file, changes in changed_files.items():
        file_path = os.path.join(repo_path, file)
        for lineno, edit in changes:
            func, cls = find_enclosing_function_and_class(file_path, lineno)
            if func is not None:
                # cls may be None if the function does not belong to class
                edits.add((cls, func))
            else:
                print(f'Error for {file_path} on line {lineno}: found cls {cls} func {func}')
    return edits

def get_patch_functions(patch_file):
    pre_edits = analyze_patch(patch_file, prefix="-")
    print(pre_edits)
    logging.info("Applying git patch...")
    os.system(f"git apply {patch_file}")
    post_edits = analyze_patch(patch_file, prefix="+")
    print(post_edits)
    logging.info("Reverting code to original state...")
    os.system(f"git apply -R {patch_file}")
    # Return the union
    return pre_edits | post_edits

