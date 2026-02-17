# import os
# import json

# ACTIVE_PROJECT = None

# def find_react_projects(search_dir):
#     """Scan for folders containing package.json + src directory."""
#     projects = []
#     for root, dirs, files in os.walk(search_dir):
#         if "package.json" in files and "src" in dirs:
#             projects.append(root)
#     return projects

# def set_active_project(path):
#     global ACTIVE_PROJECT
#     ACTIVE_PROJECT = path

# def get_active_project():
#     return ACTIVE_PROJECT

# def list_project_files():
#     if not ACTIVE_PROJECT:
#         return []
#     file_list = []
#     for root, dirs, files in os.walk(ACTIVE_PROJECT):
#         for f in files:
#             if f.endswith(".js") or f.endswith(".jsx") or f.endswith(".tsx"):
#                 file_list.append(os.path.join(root, f))
#     return file_list

# def write_file(relative_path, content):
#     if not ACTIVE_PROJECT:
#         return False
#     full_path = os.path.join(ACTIVE_PROJECT, relative_path)
#     os.makedirs(os.path.dirname(full_path), exist_ok=True)
#     with open(full_path, "w") as f:
#         f.write(content)
#     return True


# backend/project_manager.py

import os

ACTIVE_PROJECT = None

def set_active_project(path: str):
    """Set the active React project after validating."""
    global ACTIVE_PROJECT

    if not os.path.exists(path):
        return False, "Path does not exist."

    if not os.path.isfile(os.path.join(path, "package.json")):
        return False, "package.json not found — this does not look like a React project."

    if not os.path.isdir(os.path.join(path, "src")):
        return False, "src directory missing — invalid React project."

    ACTIVE_PROJECT = path
    return True, "Project successfully set."

def get_active_project():
    return ACTIVE_PROJECT

def write_file(relative_path, content):
    """Write to a file inside the active react project."""
    global ACTIVE_PROJECT
    if not ACTIVE_PROJECT:
        return False

    full_path = os.path.join(ACTIVE_PROJECT, relative_path)
    os.makedirs(os.path.dirname(full_path), exist_ok=True)

    with open(full_path, "w") as f:
        f.write(content)

    return True
