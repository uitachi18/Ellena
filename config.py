import os

# --- Model Configuration ---
# Target local LLM (ensure this is pulled via 'ollama pull phi3' or 'ollama pull llama3')
LLM_MODEL = "phi3"  # phi3 is lightweight and fits 6GB VRAM easily. llama3:8b is also possible.
EMBEDDING_MODEL = "all-MiniLM-L6-v2" # Lightweight and efficient

# --- Vector Store Configuration ---
DB_DIR = os.path.join(os.getcwd(), "chroma_db")
CHROMA_SETTINGS = {
    "persist_directory": DB_DIR,
    "anonymized_telemetry": False
}

# --- Text Splitting Configuration ---
CHUNK_SIZE = 500
CHUNK_OVERLAP = 50

# --- GUI Theme ---
THEME = "dark-blue"
APPEARANCE_MODE = "dark"
APP_TITLE = "Ellena - Local RAG Assistant"

# --- Audio Settings ---
TTS_RATE = 175  # Speed of speech
STT_TIMEOUT = 5 # Seconds of silence before stopping microphone
PHRASE_TIME_LIMIT = 10 # Max recording duration per press
