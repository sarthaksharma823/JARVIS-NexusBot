# 🤖 JARVIS-NexusBot

A lightweight, Python-based voice assistant created by **Sarthak Sharma**. **JARVIS-NexusBot** listens to voice commands, responds using text-to-speech, opens websites, searches Google and YouTube, tells the time, and sends WhatsApp messages.

---

## ✨ Features

- **Voice Recognition:** Uses `speech_recognition` with Google Web Speech API (`en-IN` locale).
- **Text-to-Speech (TTS):** Speaks responses aloud using `pyttsx4`.
- **Sleep / Wake Mode:** Put Jarvis to sleep with *"go to sleep jarvis"* and wake it back up with *"wake up"*.
- **Web Automation:** Opens YouTube, Google, and Instagram directly from voice commands.
- **Smart Search:** Searches any query on Google or YouTube.
- **Time Check:** Tells the current time on demand.
- **WhatsApp Messaging:** Sends instant WhatsApp messages to saved contacts using `pywhatkit`.
- **Custom Brain:** Includes a built-in dictionary of conversational responses.

---

## 📂 Project Files & Evolution

| File | Description |
| :--- | :--- |
| `Jarvis_Mark_1.py` | **Latest Version:** Full voice assistant with sleep/wake mode, web search, time check, and WhatsApp messaging |
| `NexusBot_Voice_v2.0.py` | Earlier voice-enabled iteration |
| `NexusBot_Voice_v1.5.py` | Initial voice assistant prototype |
| `NexusBot _Text_v1.0.py` | Original text-based version of NexusBot |
| `.gitignore` | Keeps sensitive/unnecessary files (like `config.py`) out of GitHub |

---

## 🛠️ Tech Stack & Libraries

- Python 3.x
- `pyttsx4` – Text-to-speech conversion
- `SpeechRecognition` – Voice input & recognition
- `PyAudio` – Required by `SpeechRecognition` to capture microphone input
- `pywhatkit` – Sending WhatsApp messages
- `webbrowser` – Opening URLs (built-in)
- `datetime` – Fetching current time (built-in)

---

## ⚙️ Installation & Setup

1. **Clone the repository**
   ```bash
   git clone [https://github.com/sarthaksharma823/JARVIS-NexusBot.git](https://github.com/sarthaksharma823/JARVIS-NexusBot.git)
   cd JARVIS-NexusBot

2. **Install the required dependencies**
   ```bash
   pip install pyttsx4 SpeechRecognition pywhatkit pyaudio

3. **Run JARVIS**
   ```bash
   python Jarvis_Mark_1.py

## 📂 Project Files & Evolution

| File | Description |
| :--- | :--- |
| `Jarvis_Mark_1.py` | **Latest Version:** Full voice assistant with sleep/wake mode, web search, time check, and WhatsApp messaging |
| `NexusBot_Voice_v2.0.py` | Earlier voice-enabled iteration |
| `NexusBot_Voice_v1.5.py` | Initial voice assistant prototype |
| `NexusBot _Text_v1.0.py` | Original text-based version of NexusBot |
| `.gitignore` | Keeps sensitive/unnecessary files (like `config.py`) out of GitHub |

**👤Author**
Sarthak Sharma
GitHub: @sarthaksharma823
