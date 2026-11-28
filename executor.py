import os
import sys
import subprocess

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
WORKSPACE = os.path.join(BASE_DIR, "workspace")

def run_program(filename):
    filename = os.path.basename(filename)

    if not filename.endswith(".py"):
        print("Only Python files are supported currently.")
        return

    path = os.path.realpath(os.path.join(WORKSPACE, filename))

    if os.path.commonpath([WORKSPACE, path]) != os.path.realpath(WORKSPACE):
        print("Access denied.")
        return

    if not os.path.isfile(path):
        print("Program not found:", filename)
        return

    print("\nNETH AUTOCODER: Running", filename)

    try:
        result = subprocess.run(
            [sys.executable, path],
            cwd=WORKSPACE,
            capture_output=True,
            text=True,
            timeout=10
        )

        print("\n--- PROGRAM OUTPUT ---")
        print(result.stdout or "No output")

        if result.stderr:
            print("\n--- ERROR DETECTED ---")
            print(result.stderr)

        print("\nExit code:", result.returncode)

    except subprocess.TimeoutExpired:
        print("Program stopped: execution time limit reached.")

    except Exception as error:
        print("Execution failed:", error)


if __name__ == "__main__":
    run_program("hello.py")