import customtkinter as ctk
import threading
from tkinter import filedialog, messagebox
from ingest import DocumentIngestor
from rag_engine import RAGEngine
from audio_io import AudioHandler
import config

class GauravBotApp(ctk.CTk):
    def __init__(self):
        super().__init__()

        # --- Project Setup ---
        self.title(config.APP_TITLE)
        self.geometry("900x700")
        ctk.set_appearance_mode(config.APPEARANCE_MODE)
        ctk.set_default_color_theme(config.THEME)

        # Initialize Components
        self.ingestor = DocumentIngestor()
        self.rag = RAGEngine()
        self.audio = AudioHandler()

        # UI Components
        self._setup_ui()

    def _setup_ui(self):
        # Configure Grid
        self.grid_columnconfigure(0, weight=1)
        self.grid_rowconfigure(1, weight=1)

        # --- Header ---
        self.header_frame = ctk.CTkFrame(self, height=80, corner_radius=0)
        self.header_frame.grid(row=0, column=0, sticky="nsew", padx=0, pady=0)
        
        self.title_label = ctk.CTkLabel(
            self.header_frame, 
            text="ELLENA - B.TECH ASSISTANT", 
            font=ctk.CTkFont(size=24, weight="bold")
        )
        self.title_label.pack(pady=20)

        # --- Chat Area ---
        self.chat_display = ctk.CTkTextbox(self, font=ctk.CTkFont(size=14))
        self.chat_display.grid(row=1, column=0, sticky="nsew", padx=20, pady=20)
        self.chat_display.insert("end", "Bot: Hello! I'm Ellena. Load your B.Tech syllabus PDFs to get started, or press 'Push to Talk' to ask a question.\n\n")
        self.chat_display.configure(state="disabled")

        # --- Status Bar ---
        self.status_label = ctk.CTkLabel(
            self, 
            text="Status: Ready", 
            font=ctk.CTkFont(size=12, slant="italic"),
            text_color="gray"
        )
        self.status_label.grid(row=2, column=0, padx=20, pady=(0, 10), sticky="w")

        # --- Control Panel ---
        self.control_frame = ctk.CTkFrame(self, height=100)
        self.control_frame.grid(row=3, column=0, sticky="nsew", padx=20, pady=(0, 20))

        self.ppt_button = ctk.CTkButton(
            self.control_frame, 
            text="🎙 Push to Talk", 
            command=self.handle_voice_query,
            height=50,
            font=ctk.CTkFont(size=16, weight="bold")
        )
        self.ppt_button.pack(side="left", expand=True, padx=20, pady=20)

        self.load_button = ctk.CTkButton(
            self.control_frame, 
            text="📂 Load Documents", 
            command=self.handle_ingestion,
            height=50,
            fg_color="transparent",
            border_width=2
        )
        self.load_button.pack(side="right", expand=True, padx=20, pady=20)

    def log_chat(self, sender, message):
        self.chat_display.configure(state="normal")
        self.chat_display.insert("end", f"{sender}: {message}\n\n")
        self.chat_display.see("end")
        self.chat_display.configure(state="disabled")

    def update_status(self, status, color="gray"):
        self.status_label.configure(text=f"Status: {status}", text_color=color)

    def handle_voice_query(self):
        # Run in a separate thread to prevent UI freezing
        threading.Thread(target=self._process_voice, daemon=True).start()

    def _process_voice(self):
        self.ppt_button.configure(state="disabled", text="Listening...")
        self.update_status("Listening...", "green")

        user_text = self.audio.listen()
        
        if not user_text:
            self.log_chat("System", "Could not hear you clearly.")
            self.ppt_button.configure(state="normal", text="🎙 Push to Talk")
            self.update_status("Ready")
            return

        self.log_chat("User", user_text)
        self.update_status("Thinking...", "orange")
        self.ppt_button.configure(text="Thinking...")

        # Get response from RAG Engine
        response = self.rag.query(user_text)
        
        self.log_chat("Ellena", response)
        
        # Speak response
        self.update_status("Speaking...", "blue")
        self.audio.speak(response)

        # Reset UI
        self.ppt_button.configure(state="normal", text="🎙 Push to Talk")
        self.update_status("Ready")

    def handle_ingestion(self):
        folder_selected = filedialog.askdirectory()
        if folder_selected:
            threading.Thread(target=self._process_ingestion, args=(folder_selected,), daemon=True).start()

    def _process_ingestion(self, path):
        self.load_button.configure(state="disabled", text="Processing...")
        self.update_status("Extracting PDF content...")
        
        success = self.ingestor.ingest_directory(path)
        
        if success:
            # Re-initialize RAG engine to pick up new data
            self.rag = RAGEngine()
            messagebox.showinfo("Success", "Documents ingested and indexed successfully!")
        else:
            messagebox.showerror("Error", "No PDFs found or ingestion failed.")

        self.load_button.configure(state="normal", text="📂 Load Documents")
        self.update_status("Ready")

if __name__ == "__main__":
    app = GauravBotApp()
    app.mainloop()
