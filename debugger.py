import os
import ast
import traceback

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
WORKSPACE = os.path.realpath(os.path.join(BASE_DIR, "workspace"))


def inspect_code(filename):
    filename = os.path.basename(filename)

    if not filename.endswith(".py"):
        print("Only Python files are supported.")
        return False

    path = os.path.realpath(os.path.join(WORKSPACE, filename))

    if os.path.commonpath([WORKSPACE, path]) != WORKSPACE:
        print("Access denied.")
        return False

    if not os.path.isfile(path):
        print("File not found:", filename)
        return False

    print("\nNETH AUTOCODER DEBUGGER")
    print("Inspecting:", filename)

    try:
        with open(path, "r", encoding="utf-8") as file:
            code = file.read()

        ast.parse(code)

        print("\nSUCCESS: No Python syntax errors found.")
        print("Program passed syntax inspection.")
        return True

    except SyntaxError as error:
        print("\nSYNTAX ERROR DETECTED!")
        print("Error:", error.msg)
        print("Line:", error.lineno)
        print("Column:", error.offset)
        print("Check the indicated line and correct the code.")
        return False

    except Exception:
        print("Inspection failed:")
        traceback.print_exc()
        return False


if __name__ == "__main__":
    filename = input("Enter Python filename: ")
    inspect_code(filename)