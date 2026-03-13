# Gaurav Bot / Ellena

Ellena is a fully offline, local RAG-powered voice assistant designed for B.Tech students. It uses Ollama for local LLM inference, ChromaDB for vector storage, and CustomTkinter for a modern GUI.

## Features
- **Local & Offline:** Privacy-focused RAG using Ollama.
- **Voice Assistant:** Speech-to-Text and Text-to-Speech capabilities.
- **B.Tech Support:** Specifically designed to ingest syllabus PDFs and textbooks.
- **Multi-Format:** Supports PDF and Word (.docx) documents.
- **Modern UI:** Built with CustomTkinter for a premium feel.

## Setup
1. Install [Ollama](https://ollama.com) and pull the model: `ollama pull phi3`
2. Install dependencies: `pip install -r requirements.txt`
3. Run the app: `python app.py`

*Note: For Windows users on Python 3.14+, voice input uses `sounddevice` for maximum compatibility.*
