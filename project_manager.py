import os
import re
import shutil
from datetime import datetime

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
PROJECTS_DIR = os.path.join(BASE_DIR, "projects")


def valid_name(name):
    return bool(re.fullmatch(r"[A-Za-z0-9_-]+", name))


def create_project(name, description="My software project"):

    if not valid_name(name):
        print("Invalid project name.")
        return

    path = os.path.join(PROJECTS_DIR, name)

    if os.path.exists(path):
        print("Project already exists.")
        return

    os.makedirs(path)
    os.makedirs(os.path.join(path, "src"))
    os.makedirs(os.path.join(path, "tests"))
    os.makedirs(os.path.join(path, "data"))

    readme = os.path.join(path, "README.md")

    with open(readme, "w", encoding="utf-8") as file:
        file.write(
            f"# {name}\n\n"
            f"{description}\n\n"
            f"Created: {datetime.now()}\n"
        )

    print("\nPROJECT CREATED SUCCESSFULLY!")
    print("Location:", path)


def list_projects():

    os.makedirs(PROJECTS_DIR, exist_ok=True)

    projects = [
        item for item in os.listdir(PROJECTS_DIR)
        if os.path.isdir(os.path.join(PROJECTS_DIR, item))
    ]

    print("\nYOUR PROJECTS")

    if not projects:
        print("No projects found.")
        return

    for number, project in enumerate(projects, 1):
        print(f"{number}. {project}")


def view_project(name):

    if not valid_name(name):
        print("Invalid project name.")
        return

    path = os.path.join(PROJECTS_DIR, name)

    if not os.path.isdir(path):
        print("Project not found.")
        return

    print(f"\nFILES IN PROJECT: {name}")

    for root, dirs, files in os.walk(path):
        dirs[:] = [d for d in dirs if d != "__pycache__"]

        for filename in files:
            relative = os.path.relpath(
                os.path.join(root, filename), path
            )
            print("-", relative)


def delete_project(name):

    if not valid_name(name):
        print("Invalid project name.")
        return

    path = os.path.join(PROJECTS_DIR, name)

    if not os.path.isdir(path):
        print("Project not found.")
        return

    confirmation = input(
        f"Are you sure you want to delete {name}? Type YES: "
    )

    if confirmation == "YES":
        shutil.rmtree(path)
        print("Project deleted.")
    else:
        print("Deletion cancelled.")


def main():

    os.makedirs(PROJECTS_DIR, exist_ok=True)

    print("=" * 45)
    print("     NETH PROJECT MANAGEMENT ENGINE")
    print("=" * 45)

    while True:

        print("""
1. Create project
2. List projects
3. View project files
4. Delete project
5. Exit
""")

        choice = input("Select option: ").strip()

        if choice == "1":
            name = input("Project name: ").strip()
            description = input("Project description: ").strip()

            create_project(name, description)

        elif choice == "2":
            list_projects()

        elif choice == "3":
            name = input("Project name: ").strip()
            view_project(name)

        elif choice == "4":
            name = input("Project name: ").strip()
            delete_project(name)

        elif choice == "5":
            print("Project manager closed.")
            break

        else:
            print("Invalid option.")


if __name__ == "__main__":
    main()