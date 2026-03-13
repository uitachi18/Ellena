import os
import glob
from typing import List
from PyPDF2 import PdfReader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.vectorstores import Chroma
from langchain_huggingface import HuggingFaceEmbeddings
import config

class DocumentIngestor:
    """
    Handles PDF loading, text chunking, and storage in ChromaDB.
    """
    def __init__(self):
        self.embeddings = HuggingFaceEmbeddings(model_name=config.EMBEDDING_MODEL)
        self.text_splitter = RecursiveCharacterTextSplitter(
            chunk_size=config.CHUNK_SIZE,
            chunk_overlap=config.CHUNK_OVERLAP
        )

    def load_documents(self, folder_path: str) -> List[str]:
        """
        Loads PDFs and Word documents from a folder and extracts text.
        """
        from docx import Document as DocxDocument
        
        documents = []
        # Find all PDF and DOCX files
        files = glob.glob(os.path.join(folder_path, "*.pdf")) + glob.glob(os.path.join(folder_path, "*.docx"))
        
        if not files:
            print(f"No PDF or Word files found in {folder_path}")
            return []

        for file_path in files:
            try:
                if file_path.endswith(".pdf"):
                    reader = PdfReader(file_path)
                    text = ""
                    for page in reader.pages:
                        text += page.extract_text() or ""
                    documents.append(text)
                    print(f"Successfully loaded PDF: {os.path.basename(file_path)}")
                
                elif file_path.endswith(".docx"):
                    doc = DocxDocument(file_path)
                    text = "\n".join([para.text for para in doc.paragraphs])
                    documents.append(text)
                    print(f"Successfully loaded Word: {os.path.basename(file_path)}")
                    
            except Exception as e:
                print(f"Error loading {file_path}: {e}")
        
        return documents

    def ingest_directory(self, folder_path: str):
        """
        Main workflow: Load -> Chunk -> Embed -> Store.
        """
        raw_texts = self.load_documents(folder_path)
        if not raw_texts:
            return False

        # Split texts into chunks
        chunks = self.text_splitter.create_documents(raw_texts)
        
        # Initialize or update ChromaDB
        print(f"Ingesting {len(chunks)} chunks into ChromaDB at {config.DB_DIR}...")
        vector_db = Chroma.from_documents(
            documents=chunks,
            embedding=self.embeddings,
            persist_directory=config.DB_DIR
        )
        # Chroma in recent versions persists automatically, but some versions need persist()
        # vector_db.persist()
        
        print("Ingestion complete!")
        return True

if __name__ == "__main__":
    # Test script for standalone ingestion
    import sys
    if len(sys.argv) > 1:
        path = sys.argv[1]
        ingestor = DocumentIngestor()
        ingestor.ingest_directory(path)
    else:
        print("Usage: python ingest.py <path_to_pdf_folder>")
