# # from vosk import Model, KaldiRecognizer
# # import sounddevice as sd
# # import json
# # import os

# # # Path to your model folder
# # MODEL_PATH = os.path.join("models", "vosk-model-small-en-us-0.15")

# # # Load model
# # model = Model(MODEL_PATH)
# # rec = KaldiRecognizer(model, 16000)

# # def listen():
# #     """Listen to microphone and return recognized text."""
# #     with sd.RawInputStream(samplerate=16000, blocksize=8000, dtype='int16',
# #                            channels=1) as stream:
# #         print("🎤 Listening...")
# #         while True:
# #             data = stream.read(4000)[0]
# #             if rec.AcceptWaveform(data):
# #                 result = rec.Result()
# #                 text = json.loads(result)["text"]
# #                 if text:
# #                     print(f"🗣 You said: {text}")
# #                     return text

# from vosk import Model, KaldiRecognizer
# import sounddevice as sd
# import json
# import os

# MODEL_PATH = os.path.join("models", "vosk-model-small-en-us-0.15")
# model = Model(MODEL_PATH)
# rec = KaldiRecognizer(model, 16000)

# def listen():
#     with sd.RawInputStream(samplerate=16000, blocksize=8000, dtype='int16', channels=1):
#         print("🎤 Listening...")
#         while True:
#             data = sd.RawInputStream.read(sd.RawInputStream, 4000)[0]
#             if rec.AcceptWaveform(data):
#                 result = rec.Result()
#                 text = json.loads(result)["text"]
#                 if text:
#                     print(f"🗣 You said: {text}")
#                     return text

# from vosk import Model, KaldiRecognizer
# import sounddevice as sd
# import json
# import os

# MODEL_PATH = os.path.join("models", "vosk-model-small-en-us-0.15")
# model = Model(MODEL_PATH)
# rec = KaldiRecognizer(model, 16000)

# def listen():
#     print("🎤 Listening...")

#     with sd.RawInputStream(samplerate=16000, blocksize=8000,
#                            dtype='int16', channels=1) as stream:
#         while True:
#             raw, overflow = stream.read(4000)
#             data = bytes(raw)  # <-- FIX THAT WORKS ON ALL LINUX SYSTEMS

#             if rec.AcceptWaveform(data):
#                 result = rec.Result()
#                 text = json.loads(result).get("text", "")
#                 if text:
#                     print(f"🗣 You said: {text}")
#                     return text


# backend/voice_recognition/listener.py
# from vosk import Model, KaldiRecognizer
# import sounddevice as sd
# import json
# import os
# import queue
# import threading

# MODEL_PATH = os.path.join("models", "vosk-model-small-en-us-0.15")
# SAMPLE_RATE = 16000
# BLOCK_SIZE = 4000
# MIC_DEVICE_INDEX=13
# model = Model(MODEL_PATH)
# rec = KaldiRecognizer(model, SAMPLE_RATE)

# _audio_q = queue.Queue()

# def _callback(indata, frames, time, status):
#     """This callback is called by sounddevice for each audio block."""
#     if status:
#         print("Sounddevice status:", status)
#     _audio_q.put(bytes(indata))  # ensure bytes

# def listen_once(device=None, timeout=None):
#     """Listen and return a final recognized text (blocking)."""
#     with sd.RawInputStream(samplerate=SAMPLE_RATE, blocksize=BLOCK_SIZE,
#                            dtype='int16', channels=1, callback=_callback,
#                            device=MIC_DEVICE_INDEX,):
#         print("🎤 Listening (say something)...")
#         text_accum = ""
#         while True:
#             try:
#                 data = _audio_q.get()
#             except queue.Empty:
#                 continue
#             if rec.AcceptWaveform(data):
#                 res = rec.Result()
#                 text = json.loads(res).get("text", "")
#                 return text
#             else:
#                 # partial = rec.PartialResult()   # optional: can log partials
#                 pass

# def list_input_devices():
#     """Return list of available input devices (useful to pick correct mic)."""
#     return sd.query_devices()

# backend/voice_recognition/listener.py

from vosk import Model, KaldiRecognizer
import sounddevice as sd
import json
import os
import queue
import threading

# ----------------------------
# CONFIG
# ----------------------------
# Use large or small model
MODEL_PATH = os.path.join("models", "vosk-model-small-en-us-0.15")
# Recommended: upgrade to "vosk-model-en-us-0.22" later for higher accuracy

SAMPLE_RATE = 16000
BLOCK_SIZE = 4000

# Your correct mic device
MIC_DEVICE_INDEX = 13

# ----------------------------
# GRAMMAR BOOSTING (IMPORTANT)
# Only allow or strongly bias towards these phrases
# ----------------------------
COMMAND_GRAMMAR = [
    "hey jarvis",
    "ok jarvis",
    "jarvis",

    "open browser",
    "open chrome",
    "open google",

    "open code",
    "open vscode",
    "open visual studio code",

    "open camera",
    "start camera",

    "open folder",
    "open home folder",
    "open downloads",
    "open documents",

    "create react project",
    "create a react project",
    "create new react app",

    "generate react component",
    "generate react file",
    "generate login component",
    "generate dashboard component",

    "select project",
    "Choose Project",
    "enter path",
    "create page",
    "new page",
    "add route",
    "insert route",

    "install axios",
    "install react router",
    "install tailwind",
    "install package",

    "hello jarvis",
]

# Convert grammar to JSON array string
COMMAND_GRAMMAR_JSON = json.dumps(COMMAND_GRAMMAR)

# ----------------------------
# LOAD MODEL WITH GRAMMAR
# ----------------------------
model = Model(MODEL_PATH)
rec = KaldiRecognizer(model, SAMPLE_RATE, COMMAND_GRAMMAR_JSON)

_audio_q = queue.Queue()

def _callback(indata, frames, time, status):
    """Audio stream callback (called by sounddevice)."""
    if status:
        print("Sounddevice status:", status)
    _audio_q.put(bytes(indata))  # always convert to raw bytes

def listen_once(timeout=None):
    """
    Listens for a single voice command and returns text.
    Uses grammar-boosted recognition.
    """
    print("🎤 Listening... (with grammar)")

    with sd.RawInputStream(
        samplerate=SAMPLE_RATE,
        blocksize=BLOCK_SIZE,
        dtype='int16',
        channels=1,
        device="default",
        callback=_callback
    ):
        while True:
            data = _audio_q.get()

            # When full phrase recognized
            if rec.AcceptWaveform(data):
                result = rec.Result()
                text = json.loads(result).get("text", "")
                if text:
                    print(f"🗣 You said: {text}")
                    return text
            
            # partial results (optional):
            # partial = json.loads(rec.PartialResult()).get("partial", "")
            # print("partial:", partial)



