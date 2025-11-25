from PIL import Image, ImageTk
import random

from app import record_audio, transcribe_google, ask_gemma_local, speak

import tkinter as tk
from tkinter import scrolledtext

# -------------------------------
# GUI Window
# -------------------------------

root = tk.Tk()
root.title("Voice Assistant")
root.geometry("600x500")

# Conversation Box
chat_box = scrolledtext.ScrolledText(root, wrap=tk.WORD, width=70, height=20)
chat_box.pack(pady=10)



# Buttons
def start_recording():
    chat_box.insert(tk.END, "🎤 Listening...\n")
    chat_box.see(tk.END)

    # 1. Record audio
    audio_path = record_audio()

    # 2. Convert to text
    user_text = transcribe_google(audio_path)

    if not user_text:
        chat_box.insert(tk.END, "❌ Could not understand audio.\n")
        return

    chat_box.insert(tk.END, f"🧑 You: {user_text}\n")

    # 3. AI response
    bot_reply = ask_gemma_local(user_text)

    chat_box.insert(tk.END, f"🤖 Bot: {bot_reply}\n")
    chat_box.see(tk.END)

    # 4. Speak the reply
    speak(bot_reply)


def stop_recording():
    chat_box.insert(tk.END, "⛔ Stopped.\n")


btn_frame = tk.Frame(root)
btn_frame.pack()

start_btn = tk.Button(btn_frame, text="Start", width=15, command=start_recording)
start_btn.grid(row=0, column=0, padx=10)

stop_btn = tk.Button(btn_frame, text="Stop", width=15, command=stop_recording)
stop_btn.grid(row=0, column=1, padx=10)

root.mainloop()
