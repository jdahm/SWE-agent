import subprocess
import sys

def test_collect_only_shortcut():
    # Test the original --collect-only option
    result1 = subprocess.run(
        [sys.executable, "-m", "pytest", "--collect-only", "/testbed/test_collect_only.py", "-v"],
        capture_output=True,
        text=True
    )
    
    # Test the new -C shortcut
    result2 = subprocess.run(
        [sys.executable, "-m", "pytest", "-C", "/testbed/test_collect_only.py", "-v"],
        capture_output=True,
        text=True
    )
    
    # Print the outputs for comparison
    print("Output with --collect-only:")
    print(result1.stdout)
    print("\nOutput with -C:")
    print(result2.stdout)
    
    # Check if both commands produce the same output
    assert "test_example" in result1.stdout
    assert "test_example" in result2.stdout
    assert result1.returncode == result2.returncode

if __name__ == "__main__":
    test_collect_only_shortcut()
