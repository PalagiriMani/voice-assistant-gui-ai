import os
import ssl
ssl._create_default_https_context = ssl._create_unverified_context

import sounddevice as sd
from scipy.io.wavfile import write
import speech_recognition as sr
import requests

# Speech recognizer
recognizer = sr.Recognizer()

# -------------------------------------------------------
# RECORD AUDIO
# -------------------------------------------------------
def record_audio():
    fs = 44100
    duration = 5

    print("🎤 Recording... Speak now.")
    audio = sd.rec(int(duration * fs), samplerate=fs, channels=1, dtype='float32')
    sd.wait()

    audio_int16 = (audio * 32767).astype('int16')
    write("audio.wav", fs, audio_int16)

    print("✔ Recording complete")
    return "audio.wav"

# -------------------------------------------------------
# GOOGLE SPEECH TO TEXT
# -------------------------------------------------------
def transcribe_google(file_path):
    print("⏳ Sending audio to Google STT...")

    with sr.AudioFile(file_path) as source:
        audio_data = recognizer.record(source)

    try:
        text = recognizer.recognize_google(audio_data)
        print("📝 You said:", text)
        return text
    except:
        print("❌ Could not understand")
        return None

# -------------------------------------------------------
# GEMMA 2B LOCAL AI (Ollama)
# -------------------------------------------------------
def ask_gemma_local(user_text):
    print("🤖 Generating response (Gemma 2B)...")

    url = "http://localhost:11434/api/generate"
    payload = {
        "model": "gemma:2b",
        "prompt": user_text,
        "stream": False
    }

    response = requests.post(url, json=payload)
    data = response.json()

    reply = data.get("response", "")
    print("🤖 Bot:", reply)
    return reply


import pyttsx3

def speak(text):
    engine = pyttsx3.init()
    engine.setProperty("rate", 170)  # speaking speed
    engine.setProperty("volume", 1.0)  # max volume
    engine.say(text)
    engine.runAndWait()

# -------------------------------------------------------
# MAIN
# -------------------------------------------------------
if __name__ == "__main__":
    print("✅ Voice Assistant Ready!")
    print("Say 'stop' anytime to exit.\n")

    while True:
        audio_path = record_audio()
        user_text = transcribe_google(audio_path)

        if not user_text:
            continue

        if "stop" in user_text.lower():
            print("👋 Stopping the assistant. Bye!")
            speak("Stopping the assistant. Goodbye!")
            break

        reply = ask_gemma_local(user_text)
        if reply:
            speak(reply)

