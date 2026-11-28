import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
WORKSPACE = os.path.join(BASE_DIR, "workspace")

ALLOWED_EXTENSIONS = {
    ".py", ".java", ".html", ".css",
    ".js", ".sql", ".txt", ".json"
}

def create_file(filename, code):
    os.makedirs(WORKSPACE, exist_ok=True)

    filename = os.path.basename(filename)
    extension = os.path.splitext(filename)[1].lower()

    if extension not in ALLOWED_EXTENSIONS:
        print("File type not allowed.")
        return

    path = os.path.join(WORKSPACE, filename)

    if os.path.exists(path):
        print("File already exists. Creation cancelled.")
        return

    with open(path, "w", encoding="utf-8") as file:
        file.write(code)

    print("File created successfully:", filename)
    print("Location:", path)


def create_python_project():
    code = '''print("Hello from NETH AUTOCODER!")
print("My first automated Python project.")
'''

    create_file("my_first_project.py", code)


if __name__ == "__main__":
    create_python_project()