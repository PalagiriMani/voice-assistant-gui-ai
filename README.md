# 🎤 AI Voice Assistant with GUI, Local LLM & Animated Avatar

This project is an AI-powered voice assistant built using Python.  
It listens to user speech, converts it to text, generates responses using a local AI model (Gemma 2B through Ollama), and speaks the response back using TTS.  
A graphical interface (GUI) and a robot avatar enhance user experience.

---

## 🚀 Features

### ✔ Voice Input
The assistant records your audio through the microphone.

### ✔ Speech-to-Text (Google STT)
Converts your voice into text using Google’s free SpeechRecognition API.

### ✔ Local AI Model (Gemma 2B – via Ollama)
- Completely offline  
- No API keys needed  
- Fast, efficient, privacy-friendly  
- Runs on your laptop  
- Good quality responses  

### ✔ Text-to-Speech (TTS)
Uses **edge-tts** for natural-sounding speech output.

### ✔ GUI Interface (Tkinter)
- Start/Stop buttons  
- Chat window    
- Non-blocking UI (background threading)  

### ✔ Avatar System(Future Work)
- Anime-style robot face  
- Normal, blinking, and speaking variations  
- Integrated inside the GUI  

### ✔ Conversation Log
All messages (user + bot) displayed in GUI.

---

## 🧠 AI Model Details

### **🟦 Model Used: Gemma 2B**
- Runs locally via **Ollama**
- Requires ~1.7GB download
- Fast inference
- Open-source and ideal for voice assistants

### **How I Downloaded It**
Ollama automatically downloaded and installed the model.

### **Why Gemma 2B?**
- Lightweight  
- Runs offline  
- Zero cost  
- Great accuracy  
- Beginner-friendly  

---

## 🎛 System Architecture

[Mic]==>record_audio()==>Google STT (SpeechRecognition)==>User Text==>Local LLM (Gemma 2B via Ollama)==>Bot Reply==>edge-tts==>Audio Playback==>GUI Display + Avatar Animation(Future work)


---

## 🖥️ GUI Features

- Clean layout  
- Responsive, non-freezing UI using threads  
- Chat-like window  
- Avatar that changes expressions (future work)
- Easy to use  

---


---

## 🛠 Installation Guide

### 1. Clone or download the project  
Place the files in your project folder.

### 2. Install requirements
pip install -r requirements.txt
### 3. Install PyAudio (if error)
pipwin install pyaudio

### 4. Install Ollama  
Download from:  
https://ollama.com/download

Then pull the model:
        ollama pull gemma:2b


### 5. Run GUI
python gui.py


---

## 🎤 How It Works (Step-by-Step)

1️⃣ Click **Start** in the GUI  
2️⃣ The assistant records your voice (5 seconds)  
3️⃣ Google STT converts speech → text  
4️⃣ The text goes to **Gemma 2B (local AI)** via Ollama  
5️⃣ Response is shown on screen  
6️⃣ TTS speaks the response  
7️⃣ Avatar face switches to “speaking”  (Will do in the future work)
8️⃣ Avatar returns to normal face  (Will do in the future work)
9️⃣ Ready for the next question ,click start to listen

---

## 🚧 Challenges Faced & Solutions

### 🔴 **1. PyAudio installation errors**
- “Could not find PyAudio”
- “Visual C++ required”

**Solution:**
pip install pipwin
pipwin install pyaudio

---

### 🔴 **2. API Rate Limit Errors**
Using Gemini/OpenAI caused:
- 429 errors  
- insufficient_quota  

**Solution:**  
Switched to **local AI model (Gemma 2B)** → runs offline, no quota issues.

---

### 🔴 **3. Edge-tts crash (stream_async not found)**
Different versions caused attribute errors.

**Solution:**  
Switched to `edge_tts.save()` method instead of streaming.

---

### 🔴 **4. GUI freezing**
Long operations blocked the Tkinter mainloop.

**Solution:**  
Used background threads:
```python
threading.Thread(target=start_recording_logic, daemon=True).start()


🧩 Future Improvements

Wake word detection (“Hey Buddy”)

Real-time streaming TTS

animated avatar

GPU acceleration for faster AI inference

Keyboard shortcut

Dark/light theme

🏁 Conclusion

This project successfully demonstrates:

✔ Voice input
✔ Local AI using Gemma 2B
✔ GUI interface
✔ Text-to-speech
✔ Complete conversational assistant




