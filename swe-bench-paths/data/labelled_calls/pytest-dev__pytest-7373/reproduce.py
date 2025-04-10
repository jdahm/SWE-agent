import subprocess
import sys

def main():
    print("Running pytest with the test modules...")
    result = subprocess.run(
        ["pytest", "test_module_1.py", "test_module_2.py", "-v"],
        capture_output=True,
        text=True
    )
    print(result.stdout)
    print(result.stderr)
    
    # Check if test_should_not_skip was incorrectly skipped
    if "test_should_not_skip SKIPPED" in result.stdout:
        print("\nIssue reproduced: test_should_not_skip was incorrectly skipped!")
    else:
        print("\nIssue not reproduced: test_should_not_skip was not skipped.")

if __name__ == "__main__":
    main()
