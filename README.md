# 🌟 Ellena: Your Premium Local B.Tech Intelligence Assistant

**Ellena** is a sophisticated, fully offline Retrieval-Augmented Generation (RAG) voice assistant meticulously engineered for B.Tech students and researchers. Unlike generic assistants, Ellena operates entirely on your local hardware, ensuring absolute data privacy and ultra-low latency response times.

---

## 🚀 Vision
Ellena was created to bridge the gap between vast educational resources (PDFs, Word documents, textbooks) and real-time query resolution. Designed to run on consumer-grade GPUs like the NVIDIA RTX 4050, Ellena brings the power of state-of-the-art Large Language Models (LLMs) to your desktop without the need for cloud subscriptions or internet connectivity.

## ✨ Key Features

### 🔐 100% Offline & Private
Ellena uses **Ollama** and **ChromaDB** to handle processing and storage locally. Your study materials, queries, and voice data never leave your machine.

### 🎙️ Intelligent Voice Interface
Equipped with a custom **sounddevice** recording backend and **Google STT** (offline capable architectures supported), Ellena provides a seamless "Push to Talk" experience. It doesn't just display answers; it speaks them back to you using a natural text-to-speech engine.

### 📚 Multiformat Document Intelligence
Ellena isn't limited to one file type. Seamlessly ingest:
- **PDFs:** Deep extraction of syllabi, research papers, and textbooks.
- **Word Documents (.docx):** Full support for lecture notes and assignment drafts.

### 🧠 Grounded Knowledge (RAG)
By using a retrieval-augmented pipeline, Ellena ensures that her answers are not "hallucinated." Every response is grounded in the documents *you* provide, making her the perfect companion for technical study.

### 🎨 Modern Aesthetic GUI
Built with **CustomTkinter**, Ellena features a sleek, dark-themed responsive interface designed to look premium on modern Windows environments.

---

## 🛠️ Technical Stack
- **Orchestration:** LangChain (Modular Architecture)
- **Local LLM:** Ollama (Recommended: `phi3` or `llama3`)
- **Embeddings:** HuggingFace `all-MiniLM-L6-v2`
- **Vector Storage:** ChromaDB (Persistent Local Storage)
- **GUI:** CustomTkinter
- **Audio:** `sounddevice` & `pyttsx3`

---

## 💻 System Configuration
- **Hardware Target:** NVIDIA RTX 4050 (6GB VRAM)
- **Memory Requirements:** 16GB DDR5
- **CPU:** Intel i5 13th Gen (or higher)
- **Quantization:** Supports 4-bit quantized models for OOM prevention.

---

## 🔧 Installation & Setup

1. **Install Ollama**
   Download from [ollama.com](https://ollama.com) and pull the intelligence model:
   ```bash
   ollama pull phi3
   ```

2. **Clone the Intelligence Core**
   ```bash
   git clone https://github.com/uitachi18/ellena.git
   cd ellena
   ```

3. **Deploy Dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Initialize Ellena**
   ```bash
   python app.py
   ```

---

## 📖 Usage Guide
1. **Intelligence Feeding:** Use the "Load Documents" button to point Ellena to your study material folder.
2. **Indexing:** Wait for the "Ready" status as Ellena builds her local knowledge base.
3. **Querying:** Type your question or use "Push to Talk" to ask verbally.
4. **Learning:** Ellena will retrieve specific chunks from your materials and provide a concise, educational answer.

---

### 👨‍💻 Developed By
An advanced R&D project by **uitachi18**. Built for the future of decentralized AI education.
