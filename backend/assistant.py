# backend/assistant.py
# from backend.voice_recognition.listener import listen_once, list_input_devices
from backend.voice_recognition.listener import listen_once
from backend.model_engine.code_model import generate_react_code
from backend.router_insert import insert_route_in_appjs
from backend.system_control import open_browser, open_code, open_camera, open_folder, create_react_project, install_npm_package
from backend.tts_engine import speak
from backend.project_analyzer import scan_project_structure, load_memory
from backend.project_manager import (
    set_active_project,
    get_active_project,
    write_file
)
import os
import re

WAKE_WORDS = ["hello","hey","sir"]

def is_wake_word(text: str) -> bool:
    t = text.lower()
    return any(w in t for w in WAKE_WORDS)

def handle_command(command: str):
    cmd = command.lower()
    # React project creation
    if "create react project" in cmd or re.search(r"\bcreate (a )?react\b", cmd):
        speak("Creating React project. What do you want to name it?")
        # For simplicity here we default name; you can expand to ask name voice flow
        name = "my-jarvis-app"
        speak(f"Creating project {name}")
        create_react_project(name)
        speak("Project created.")
        return

    # Generate component via CodeLlama
    # if "generate" in cmd and ("react" in cmd or "component" in cmd or "login" in cmd):
    #     speak("Generating React code using code model.")
    #     prompt = f"Write a React component: {command}"
    #     out = generate_react_code(prompt)
    #     # save output to file
    #     filename = "GeneratedComponent.js"
    #     with open(filename, "w") as f:
    #         f.write(out)
    #     speak(f"Saved generated code to {filename}")
    #     return

    # OS actions
    if "open browser" in cmd or "open chrome" in cmd or "open google" in cmd or "chrome" in cmd:
        speak("Opening browser")
        open_browser()
        return

    if "open code" in cmd or "open vscode" in cmd or "open visual studio code" in cmd:
        speak("Opening Visual Studio Code")
        open_code()
        return

    if "open camera" in cmd or "start camera" in cmd:
        speak("Opening camera")
        open_camera()
        return

    if "open folder" in cmd:
        # try to parse folder name
        target = "."
        m = re.search(r"open folder (.+)", cmd)
        if m:
            target = m.group(1).strip()
        speak(f"Opening folder {target}")
        open_folder(target)
        return

    if "install package" in cmd or "install" in cmd and "npm" in cmd:
        # crude parse: "install axios in project my-app"
        m = re.search(r"install (\S+)", cmd)
        pkg = m.group(1) if m else None
        if pkg:
            speak(f"Installing {pkg}")
            install_npm_package(pkg, ".")
            speak(f"Installed {pkg}")
        else:
            speak("Package name not recognized.")
        return
    
    # if "select project" in cmd or "choose project" in cmd or "work on project" in cmd:
    #     speak("Searching for React projects, please wait.")

    #     projects = find_react_projects("/home/mohammadfaazil/")  # adjust path

    #     if not projects:
    #         speak("I could not find any React projects.")
    #         return

    #     speak("I found the following projects:")
    #     for p in projects:
    #         speak(os.path.basename(p))

    #     speak("Which project do you want to work on?")
    #     choice = listen_once()

    #     for p in projects:
    #         if choice.lower() in p.lower():
    #             set_active_project(p)
    #             speak(f"Okay, working on project {os.path.basename(p)}")
    #             return

    #     speak("I could not understand which project you meant.")
    #     return
    # inside handle_command()

    if "select project" in cmd or "set project" in cmd or "choose project" in cmd:
        speak("Please say the full directory path of your React project.")
        
        # example: /home/user/Desktop/my-react-app
        path = listen_once()
        
        success, message = set_active_project(path)

        speak(message)

        if success:
            speak(f"Working on project located at {path}")
        return
    
    if "enter path" in cmd:
        speak("Please type the directory path into the console.")
        path = input("Enter project path: ").strip()
        success, message = set_active_project(path)
        if success:
            speak("Scanning project structure.")
            memory = scan_project_structure(path)
            speak("Project structure loaded.")
        speak(message)
        return


    
    if "new page" in cmd or "create page" in cmd:
        project = get_active_project()
        if not project:
            speak("Please select a project first.")
            return

        speak("What should be the page name?")
        page_name = listen_once().replace(" ", "")

        speak("Generating the React page.")
        
        prompt = f"""
        Create a React component named {page_name} that displays the text 'Hello'
        centered on the page using simple CSS. Use functional components.
        """

        jsx = generate_react_code(prompt)

        relative_path = f"src/pages/{page_name}.js"
        write_file(relative_path, jsx)

        speak(f"Page {page_name} has been created.")
        return

    if "add route" in cmd or "insert route" in cmd:

        memory = load_memory()
        if not memory:
            speak("No project selected. Please select a project first using 'select project'.")
            return

        routes_file = memory.get("routes_file")

        if not routes_file:
            speak("No route file found in your project.")
            return

        # Get page name
        speak("What is the page name?")
        component_name = input("Enter page name: ").strip()

        # Assume pages live inside src/pages/
        component_path = f"./pages/{component_name}.js"

        # Get route path
        speak("What should be the route path?")
        route_path = input("Enter route path: ").strip()

        # Load App.js
        with open(routes_file, "r") as f:
            content = f.read()

        # Insert route properly
        updated = insert_route_in_appjs(content, component_name, component_path, route_path)

        # Save file
        with open(routes_file, "w") as f:
            f.write(updated)

        speak(f"Route for {component_name} added successfully.")
        return


    # fallback
    speak("Sorry, I did not understand that. I can create React projects, generate components, or open apps.")

def run_assistant():
    speak("HI Boss, How may I help you")
    while True:
        # passive listening: recognize short utterance
        text = listen_once()
        if not text:
            continue
        print("→ Recognized:", text)
        # wake-word gating
        # if is_wake_word(text):
        # speak("HI Boss, How may I help you")
            # after wake, listen for the real command
        command = listen_once()
        if command:
            print("Command:", command)
            speak(f"You said {command}")
            handle_command(command)
        # else:
        #     print("No wake-word detected; waiting...")
