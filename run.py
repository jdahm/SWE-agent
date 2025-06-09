#!/usr/bin/env python3

# ==============================================================================
#
# run_in_subdirs_mp.py
#
# Description:
#   This script executes a specified Python script within each immediate
#   subdirectory of a given top-level directory using multiprocessing for
#   concurrent execution. It passes the subdirectory path to the script
#   using the '-d' flag.
#
# Usage:
#   python3 run_in_subdirs_mp.py <top_level_directory> <python_script_to_run> [-p PROCESSES]
#
# Arguments:
#   top_level_directory  - The path to the main directory containing the
#                          subdirectories where the script should run.
#   python_script_to_run - The path to the Python script to execute.
#                          This script should be able to accept a '-d' argument.
#
# Optional Arguments:
#   -p, --processes      - The number of parallel processes to use. Defaults to
#                          the number of available CPU cores.
#
# Example:
#   python3 run_in_subdirs_mp.py /path/to/projects /path/to/my_script.py
#
# ==============================================================================

import os
import sys
import argparse
import subprocess
from multiprocessing import Pool, cpu_count

def run_script_in_dir(args_tuple):
    """
    Worker function executed by each process in the pool.
    It runs the specified script in a given subdirectory.

    Args:
        args_tuple (tuple): A tuple containing the subdirectory path and the
                            absolute path to the Python script to run.

    Returns:
        str: A formatted string containing the output (stdout and stderr)
             from the script execution, or an error message.
    """
    subdir_path, script_path = args_tuple
    print(f"INFO: Processing directory: {subdir_path}")

    try:
        # Use subprocess.run to execute the script.
        # - We now pass the subdirectory path via the '-d' flag.
        # - `cwd` changes the working directory just for this command. This is
        #   safer than os.chdir() in a multiprocessing context.
        # - `sys.executable` ensures we use the same Python interpreter that is
        #   running this main script.
        # - `capture_output=True` and `text=True` capture stdout/stderr.
        # - `check=True` will raise a CalledProcessError if the script exits
        #   with a non-zero status (i.e., an error).
        result = subprocess.run(
            [sys.executable, script_path, "-d", subdir_path],
            cwd=subdir_path,
            capture_output=True,
            text=True,
            check=True
        )
        # Format a success message with the script's output
        output = f"SUCCESS: {os.path.basename(subdir_path)}\n"
        output += f"----------------- STDOUT -----------------\n"
        output += f"{result.stdout.strip()}\n"
        if result.stderr:
            output += f"----------------- STDERR -----------------\n"
            output += f"{result.stderr.strip()}\n"
        return output

    except FileNotFoundError:
        return f"ERROR: '{sys.executable}' not found. Is Python in your PATH?"
    except subprocess.CalledProcessError as e:
        # This catches scripts that exit with an error code.
        error_output = f"FAILURE: {os.path.basename(subdir_path)} (Exit Code: {e.returncode})\n"
        error_output += f"----------------- STDOUT -----------------\n"
        error_output += f"{e.stdout.strip()}\n"
        error_output += f"----------------- STDERR -----------------\n"
        error_output += f"{e.stderr.strip()}\n"
        return error_output
    except Exception as e:
        return f"CRITICAL FAILURE in {os.path.basename(subdir_path)}: {e}"

def main():
    """
    Parses command-line arguments, finds subdirectories, and uses a process
    pool to execute the target script in each one.
    """
    parser = argparse.ArgumentParser(
        description="Run a Python script in each immediate subdirectory of a given directory using multiprocessing.",
        formatter_class=argparse.RawTextHelpFormatter
    )
    parser.add_argument("top_level_dir", help="The path to the main directory containing the subdirectories.")
    parser.add_argument("python_script", help="The path to the Python script to execute.")
    parser.add_argument(
        "-p", "--processes",
        type=int,
        default=cpu_count(),
        help=f"Number of processes to use. Defaults to the number of CPU cores ({cpu_count()})."
    )

    args = parser.parse_args()

    top_dir = args.top_level_dir
    script_path = args.python_script
    num_processes = args.processes

    # --- Input Validation ---
    if not os.path.isdir(top_dir):
        print(f"Error: Directory '{top_dir}' not found.", file=sys.stderr)
        sys.exit(1)

    if not os.path.isfile(script_path):
        print(f"Error: Python script '{script_path}' not found.", file=sys.stderr)
        sys.exit(1)

    # Convert to an absolute path to avoid issues when running from subdirectories.
    script_abs_path = os.path.abspath(script_path)

    # --- Find Subdirectories ---
    try:
        # Use os.scandir for efficiency. It yields DirEntry objects.
        subdirectories = [d.path for d in os.scandir(top_dir) if d.is_dir()]
    except OSError as e:
        print(f"Error scanning directory '{top_dir}': {e}", file=sys.stderr)
        sys.exit(1)

    if not subdirectories:
        print("No subdirectories found to process.")
        sys.exit(0)

    print("--- Job Configuration ---")
    print(f"Top-level directory: {os.path.abspath(top_dir)}")
    print(f"Python script to run: {script_abs_path}")
    print(f"Found {len(subdirectories)} subdirectories.")
    print(f"Using {num_processes} parallel processes.")
    print("-------------------------\n")

    # --- Multiprocessing Execution ---
    # Create a list of argument tuples for our worker function.
    tasks = [(subdir, script_abs_path) for subdir in subdirectories]

    with Pool(processes=num_processes) as pool:
        # pool.map applies the worker function to each item in the tasks list.
        # It conveniently collects all the return values into a list.
        results = pool.map(run_script_in_dir, tasks)

    # --- Print Results ---
    print("\n--- Execution Summary ---")
    for result in results:
        print(result)
        print("="*40)
    print("All tasks completed.")

if __name__ == "__main__":
    main()
