from langchain_community.vectorstores import Chroma
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.llms import Ollama
from langchain_core.prompts import PromptTemplate
import config
import os

class RAGEngine:
    """
    Main RAG logic: fetches from ChromaDB and generates response via Ollama.
    Bypasses the 'langchain' meta-package which is currently problematic.
    """
    def __init__(self):
        # Initialize Embeddings
        self.embeddings = HuggingFaceEmbeddings(model_name=config.EMBEDDING_MODEL)
        
        # Initialize LLM (Ollama)
        # Note: We use the community Ollama class but prioritize the model name from config
        self.llm = Ollama(model=config.LLM_MODEL)
        
        # Connect to existing ChromaDB
        if os.path.exists(config.DB_DIR):
            self.vector_db = Chroma(
                persist_directory=config.DB_DIR,
                embedding_function=self.embeddings
            )
        else:
            self.vector_db = None
            print("Warning: Vector database not found. Ingestion required.")

        # Define Prompt Template
        self.template = """
        You are 'Ellena', a helpful offline voice assistant for B.Tech students.
        Use the following pieces of retrieved context to answer the student's question.
        If you don't know the answer, just say that you don't know, don't try to make up an answer.
        Keep your response educational, concise (max 3-4 sentences), and suitable for text-to-speech.

        Context: {context}
        Question: {question}

        Answer:
        """
        self.prompt = PromptTemplate(
            template=self.template,
            input_variables=["context", "question"]
        )

    def query(self, user_question: str) -> str:
        """
        Retrieves context and generates an answer manually.
        """
        if not self.vector_db:
            return "The vector database is currently empty. Please load some documents first so I can help you with your B.Tech studies!"

        try:
            # 1. Retrieve top 3 documents
            retriever = self.vector_db.as_retriever(search_kwargs={"k": 3})
            docs = retriever.invoke(user_question)
            
            # 2. Format context
            context_text = "\n\n".join([doc.page_content for doc in docs])
            
            # 3. Format prompt
            formatted_prompt = self.prompt.format(context=context_text, question=user_question)
            
            # 4. Generate response via LLM
            # llm() is deprecated in favor of invoke() in newer community versions
            response = self.llm.invoke(formatted_prompt)
            
            return response
        except Exception as e:
            return f"Error generating response: {str(e)}"

if __name__ == "__main__":
    # Test script
    engine = RAGEngine()
    print(engine.query("What is the syllabus about?"))
