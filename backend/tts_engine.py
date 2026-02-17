# backend/tts_engine.py
import pyttsx3

engine = pyttsx3.init()

def speak(text: str):
    print(f"🗣 Jarvis: {text}")
    engine.say(text)
    engine.runAndWait()
