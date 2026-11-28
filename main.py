import os
from datetime import datetime

from programmer import create_file
from executor import run_program
from debugger import inspect_code

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

def setup():
    for folder in ["workspace", "projects", "logs"]:
        os.makedirs(os.path.join(BASE_DIR, folder), exist_ok=True)

    print("=" * 50)
    print("          NETH AUTOCODER")
    print("       PROGRAMMING CONTROL SYSTEM")
    print("=" * 50)
    print("System: ONLINE")
    print("AI engine: NOT CONNECTED")
    print("File engine: READY")
    print("Execution engine: READY")
    print("Debugger: READY")
    print("\nType help for commands.")

def save_log(message):
    path = os.path.join(BASE_DIR, "logs", "activity.log")

    with open(path, "a", encoding="utf-8") as file:
        now = datetime.now().strftime("%Y-%m-%d %I:%M:%S %p")
        file.write(f"[{now}] {message}\n")

def main():
    setup()

    while True:
        try:
            command = input("\nNETH AUTOCODER > ").strip().lower()

            if command == "exit":
                save_log("System stopped")
                print("NETH AUTOCODER closed.")
                break

            elif command == "help":
                print("""
AVAILABLE COMMANDS

status  - Check system status
create  - Create a programming file
run     - Execute a Python file
debug   - Inspect Python syntax
help    - Show commands
exit    - Close the system
""")

            elif command == "status":
                print("\nSYSTEM STATUS")
                print("Main system: ONLINE")
                print("File engine: READY")
                print("Execution engine: READY")
                print("Debugger: READY")
                print("AI engine: WAITING FOR OLLAMA")

            elif command == "create":
                filename = input("Enter filename: ").strip()

                print("Enter code below.")
                print("Type END on a new line to finish.")

                lines = []

                while True:
                    line = input()
                    if line == "END":
                        break
                    lines.append(line)

                code = "\n".join(lines)

                create_file(filename, code)
                save_log("Created file: " + filename)

            elif command == "run":
                filename = input("Enter Python filename: ").strip()

                run_program(filename)
                save_log("Executed: " + filename)

            elif command == "debug":
                filename = input("Enter Python filename: ").strip()

                inspect_code(filename)
                save_log("Inspected: " + filename)

            elif command == "":
                continue

            else:
                print("Unknown command. Type help.")

        except KeyboardInterrupt:
            print("\nOperation interrupted.")

        except Exception as error:
            print("ERROR:", error)
            save_log("Error: " + str(error))

if __name__ == "__main__":
    main()