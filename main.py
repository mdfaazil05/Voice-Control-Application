# from backend.voice_recognition.listener import listen
# from backend.system_control import run_command
# import os
# from backend.model_engine.code_model import get_react_code
# from backend.tts_engine import speak

# if __name__ == "__main__":
#     while True:
#         speak("Hi Boss, How may I help you")
#         command = listen()

#         if "create react" in command:
#             project_name = "my-jarvis-app"
#             os.system(f"npx create-react-app {project_name}")

#         elif "login page" in command:
#             code = get_react_code("Write a React login page component.")
#             with open("Login.js", "w") as f:
#                 f.write(code)
#             print("✅ Login page saved as Login.js")

#         else:
#             run_command(command)

# main.py
from backend.assistant import run_assistant

if __name__ == "__main__":
    run_assistant()
