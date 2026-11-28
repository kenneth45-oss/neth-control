import streamlit as st
import os
import ast
import subprocess
import sys
from datetime import datetime

BASE = os.path.dirname(os.path.abspath(__file__))
WORKSPACE = os.path.join(BASE, "workspace")
PROJECTS = os.path.join(BASE, "projects")
LOGS = os.path.join(BASE, "logs")

for folder in [WORKSPACE, PROJECTS, LOGS]:
    os.makedirs(folder, exist_ok=True)

st.set_page_config(
    page_title="NETH AUTOCODER",
    page_icon="🤖",
    layout="wide"
)

def log(message):
    path = os.path.join(LOGS, "activity.log")
    with open(path, "a", encoding="utf-8") as f:
        f.write(f"[{datetime.now()}] {message}\n")

st.title("🤖 NETH AUTOCODER")
st.caption("Personal Automated Programming System")

# Sidebar
st.sidebar.title("NETH CONTROL")
page = st.sidebar.radio(
    "Navigation",
    ["Dashboard", "Code Creator", "Run Programs",
     "Debugger", "Projects", "Activity Logs"]
)

st.sidebar.divider()
st.sidebar.success("Main system: ONLINE")
st.sidebar.info("AI engine: WAITING FOR OLLAMA")

# Dashboard
if page == "Dashboard":
    st.header("System Overview")

    files = [
        f for f in os.listdir(WORKSPACE)
        if os.path.isfile(os.path.join(WORKSPACE, f))
    ]

    projects = [
        f for f in os.listdir(PROJECTS)
        if os.path.isdir(os.path.join(PROJECTS, f))
    ]

    col1, col2, col3, col4 = st.columns(4)

    col1.metric("System", "ONLINE")
    col2.metric("Workspace Files", len(files))
    col3.metric("Projects", len(projects))
    col4.metric("AI Engine", "OFFLINE")

    st.divider()
    st.subheader("Available Engines")

    st.write("🟢 File Creation Engine")
    st.write("🟢 Program Execution Engine")
    st.write("🟢 Syntax Debugger")
    st.write("🟢 Project Manager")
    st.write("🟡 Local AI Engine - Coming tomorrow")

    st.success("NETH AUTOCODER dashboard is running.")

# Code Creator
elif page == "Code Creator":
    st.header("Create Programming Files")

    filename = st.text_input("Filename", placeholder="example.py")

    code = st.text_area(
        "Write your code",
        height=300,
        placeholder="print('Hello from NETH AUTOCODER')"
    )

    if st.button("Create File"):
        name = os.path.basename(filename.strip())
        allowed = [".py", ".java", ".html", ".css",
                   ".js", ".sql", ".txt", ".json"]

        if not name or os.path.splitext(name)[1].lower() not in allowed:
            st.error("Enter a valid supported filename.")
        else:
            path = os.path.join(WORKSPACE, name)

            if os.path.exists(path):
                st.error("File already exists. Choose another name.")
            else:
                with open(path, "w", encoding="utf-8") as f:
                    f.write(code)

                log("Created file: " + name)
                st.success(f"{name} created successfully!")

# Program Runner
elif page == "Run Programs":
    st.header("Execute Python Programs")

    files = [
        f for f in os.listdir(WORKSPACE)
        if f.endswith(".py")
        and os.path.isfile(os.path.join(WORKSPACE, f))
    ]

    if files:
        selected = st.selectbox("Select Python file", files)

        if st.button("Run Program"):
            path = os.path.realpath(
                os.path.join(WORKSPACE, selected)
            )

            if os.path.commonpath([WORKSPACE, path]) != os.path.realpath(WORKSPACE):
                st.error("Access denied.")
            else:
                try:
                    result = subprocess.run(
                        [sys.executable, path],
                        cwd=WORKSPACE,
                        capture_output=True,
                        text=True,
                        timeout=10
                    )

                    st.subheader("Program Output")
                    st.code(result.stdout or "No output")

                    if result.stderr:
                        st.error("Program reported an error")
                        st.code(result.stderr)

                    st.write("Exit code:", result.returncode)
                    log("Executed: " + selected)

                except subprocess.TimeoutExpired:
                    st.error("Execution timed out.")

                except Exception as error:
                    st.error(str(error))
    else:
        st.info("No Python files found in workspace.")

# Debugger
elif page == "Debugger":
    st.header("Python Syntax Debugger")

    files = [
        f for f in os.listdir(WORKSPACE)
        if f.endswith(".py")
        and os.path.isfile(os.path.join(WORKSPACE, f))
    ]

    if files:
        selected = st.selectbox("Choose file to inspect", files)

        if st.button("Inspect Code"):
            path = os.path.realpath(
                os.path.join(WORKSPACE, selected)
            )

            try:
                with open(path, "r", encoding="utf-8") as f:
                    code = f.read()

                ast.parse(code)
                st.success("No syntax errors found!")
                log("Inspected: " + selected)

            except SyntaxError as error:
                st.error(f"Syntax error: {error.msg}")
                st.write("Line:", error.lineno)

    else:
        st.info("No Python files available.")

# Projects
elif page == "Projects":
    st.header("Project Management")

    name = st.text_input("Project name")
    description = st.text_area("Project description")

    if st.button("Create Project"):
        if not name or not all(
            c.isalnum() or c in "_-" for c in name
        ):
            st.error("Use letters, numbers, underscores or hyphens.")
        else:
            path = os.path.join(PROJECTS, name)

            if os.path.exists(path):
                st.warning("Project already exists.")
            else:
                os.makedirs(os.path.join(path, "src"))
                os.makedirs(os.path.join(path, "tests"))
                os.makedirs(os.path.join(path, "data"))

                with open(os.path.join(path, "README.md"),
                          "w", encoding="utf-8") as f:
                    f.write(f"# {name}\n\n{description}")

                log("Created project: " + name)
                st.success("Project created!")

    st.divider()
    st.subheader("Existing Projects")

    for project in os.listdir(PROJECTS):
        path = os.path.join(PROJECTS, project)

        if os.path.isdir(path):
            with st.expander(project):
                for root, dirs, files in os.walk(path):
                    for filename in files:
                        st.write(os.path.relpath(
                            os.path.join(root, filename), path
                        ))

# Activity Logs
elif page == "Activity Logs":
    st.header("System Activity Logs")

    path = os.path.join(LOGS, "activity.log")

    if os.path.exists(path):
        with open(path, "r", encoding="utf-8") as f:
            content = f.read()

        st.code(content or "No activities recorded.")
    else:
        st.info("No activity logs yet.")

st.divider()
st.caption("NETH AUTOCODER | Built with Python")