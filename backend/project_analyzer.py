import os
import json

PROJECT_MEMORY_FILE = "project_memory.json"

def scan_project_structure(project_root):
    memory = {"pages": [], "components": [], "routes_file": None}

    for root, dirs, files in os.walk(project_root):
        for f in files:
            full = os.path.join(root, f)

            # Remember pages
            if "pages" in root and f.endswith(".js"):
                memory["pages"].append(full)

            # Remember components
            if "components" in root and f.endswith(".js"):
                memory["components"].append(full)

            # Detect routes (App.js or routes.js)
            if f in ("App.js", "routes.js"):
                memory["routes_file"] = full

    save_memory(memory)
    return memory

def save_memory(memory):
    with open(PROJECT_MEMORY_FILE, "w") as f:
        json.dump(memory, f, indent=2)

def load_memory():
    if not os.path.exists(PROJECT_MEMORY_FILE):
        return None
    with open(PROJECT_MEMORY_FILE) as f:
        return json.load(f)
