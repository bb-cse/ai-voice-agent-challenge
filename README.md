🗣️ AI Voice Agent: Your Conversational AI Assistant
This project develops a sophisticated AI Voice Agent capable of engaging in multi-turn conversations, understanding natural speech, and responding with synthesized voice. It integrates several cutting-edge AI services to create a seamless voice-to-voice interaction experience.

✨ Features
🎙️ Voice Input: Records user's speech directly from the microphone.

🧠 Speech-to-Text (STT): Transcribes spoken queries into text using a powerful AI service.

💬 Large Language Model (LLM) Integration: Processes user queries and generates intelligent, contextual responses using Google's Gemini.

🎧 Text-to-Speech (TTS): Converts the LLM's text responses into natural-sounding speech using a high-quality AI voice.

📚 Chat History: Maintains conversation context across multiple turns, allowing the LLM to remember previous interactions.

✅ Robust Error Handling: Gracefully manages API failures (STT, LLM, TTS) with informative messages and fallback audio responses.

🚀 Streamlined UI: A clean, intuitive user interface with a single button for recording and status updates.

💻 Technologies Used
Backend Framework: Flask (Python)

Web Server: Werkzeug (integrated with Flask)

CORS Handling: Flask-CORS

Speech-to-Text (STT): AssemblyAI Python SDK

Large Language Model (LLM): Google Gemini API (google-generativeai Python SDK)

Text-to-Speech (TTS): Murf AI API (murf Python SDK)

Fallback TTS: gTTS (Google Text-to-Speech)

Audio Processing: pydub (requires ffmpeg system-wide)

Temporary File Handling: tempfile (Python built-in)

Frontend: HTML, JavaScript, Tailwind CSS (for styling)

🏗️ Architecture
The application follows a client-server architecture:

Frontend (Browser):

HTML provides the user interface (microphone button, conversation log).

JavaScript handles microphone access (MediaRecorder API), records audio, and sends it as a FormData object to the Flask backend.

It receives the LLM's audio response URL and plays it back, while also updating the conversation log.

Backend (Flask Server - backend.py):

A single POST /agent/chat/{session_id} endpoint orchestrates the entire conversation flow.

Audio Reception: Receives the recorded .webm audio file.

Transcription: Uses AssemblyAI to convert the audio to text.

Chat History Management: Stores conversation turns in an in-memory dictionary (chat_sessions) keyed by session_id. It fetches previous messages, appends the new user query, and appends the LLM's response.

LLM Interaction: Sends the full chat history to Google Gemini to generate a contextual text response.

Speech Synthesis: Sends the LLM's text response to Murf AI to generate an audio file.

Error Handling: Implements robust try-except blocks around all API calls. If an error occurs, it generates a fallback audio message using gTTS and returns it to the client.

Audio Serving: A /audio_storage/<path:filename> route serves the generated .mp3 audio files (both Murf and gTTS fallback) back to the client.

🚀 How to Run the Project
Follow these steps to get your AI Voice Agent up and running:

1. Project Setup
Create a project folder (e.g., voice-agent-project).

Inside, create a templates folder.

Place backend.py in the root folder.

Place index.html inside the templates folder.

voice-agent-project/
├── backend.py
└── templates/
    └── index.html

2. Install System Dependencies
FFmpeg: This is crucial for audio processing (pydub relies on it).

Windows: Download a release build (e.g., ffmpeg-release-essentials.zip) from gyan.dev. Unzip it, move the folder (e.g., ffmpeg-7.1.1-essentials_build) to C:\ffmpeg, and add C:\ffmpeg\bin to your system's PATH environment variable.

macOS: brew install ffmpeg

Linux (Ubuntu/Debian): sudo apt update && sudo apt install ffmpeg

Verify FFmpeg: Open a new terminal and run ffmpeg -version. You should see version information.

3. Install Python Dependencies
Open your terminal, navigate to your voice-agent-project directory, and run:

pip install Flask Flask-CORS pydub gTTS assemblyai murf google-generativeai

4. Set Environment Variables (API Keys)
You need API keys for AssemblyAI, Murf AI, and Google Gemini.

AssemblyAI: Get your key from AssemblyAI Dashboard.

Murf AI: Get your key from Murf AI Dashboard.

Google Gemini: Get your key from Google AI Studio.

Open your backend.py file and replace the placeholder values with your actual API keys:

ASSEMBLYAI_API_KEY = "YOUR_ASSEMBLYAI_API_KEY"
MURF_API_KEY = "YOUR_MURF_API_KEY"
GEMINI_API_KEY = "YOUR_GEMINI_API_KEY"

5. Run the Server
Open your terminal, navigate to your voice-agent-project directory, and run:

python backend.py

Leave this terminal window open. It will show server logs and any debugging information.

6. Access the UI
Open your web browser and go to:

http://127.0.0.1:5000/

7. Interact with the Agent
Click the microphone button to start recording your query.

Click it again to stop recording.

The agent will transcribe your speech, send it to Gemini, get a response, synthesize it with Murf, and play it back to you! The conversation history will be displayed in the log.

📸 Screenshot for LinkedIn
For your LinkedIn post, take a screenshot of your README.md file in your code editor (like VS Code or Notepad) that shows the project overview, features, and technologies. Ensure the top sections are clearly visible within the viewport.