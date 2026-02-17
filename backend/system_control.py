# import os
# import subprocess

# def run_command(text):
#     if "notepad" in text:
#         os.system("notepad")
#     elif "camera" in text:
#         subprocess.run("start microsoft.windows.camera:", shell=True)
#     elif "open browser" in text:
#         os.system("start chrome")
#     elif "new react project" in text:
#         os.system("npx create-react-app my-jarvis-app")
#     else:
#         print("⚠ Command not recognized.")

# backend/system_control.py
import os
import subprocess
import shlex

def open_browser(url: str = "https://www.google.com"):
    subprocess.Popen(["xdg-open", url])

def open_code(path: str = "."):
    # Requires 'code' (VS Code CLI) to be installed
    try:
        subprocess.Popen(["code", path])
    except Exception:
        subprocess.Popen(["xdg-open", path])

def open_camera():
    # Common Linux camera app: cheese
    # If not installed, user can install 'cheese'
    try:
        subprocess.Popen(["cheese"])
    except Exception:
        # fallback to simple video player (may not work)
        print("Could not open Cheese. Install it with: sudo apt install cheese")

def open_folder(path: str):
    subprocess.Popen(["xdg-open", path])

def create_react_project(name: str = "my-jarvis-app", cwd: str = "."):
    command = f"npx create-react-app {shlex.quote(name)}"
    return subprocess.call(command, shell=True, cwd=cwd)

def install_npm_package(package: str, project_path: str = "."):
    command = f"npm install {shlex.quote(package)}"
    return subprocess.call(command, shell=True, cwd=project_path)
