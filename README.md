# Agentic AI PDF Chatbot (RAG-based PDF Analyzer)

An end-to-end **Agentic AI system** that allows users to upload PDF documents (e.g., resumes) and interact with them using a **ChatGPT-like interface**.  
The system uses **Retrieval-Augmented Generation (RAG)** with vector memory to provide accurate, grounded answers.



##  Features

-  Upload any PDF (Resume, Notes, Research Paper)
-  Chat-style Question Answering (ChatGPT-like UI)
-  Agentic AI with Planning + Memory + QA
-  Retrieval-Augmented Generation (RAG)
-  Confidence score for every answer
-  Light & Dark mode toggle
-  Typing animation (real-time feel)
-  FastAPI backend



##  System Architecture

The system follows an **Agentic AI architecture** with modular components:

1. **PDF Ingestion Tool**
   - Extracts text from uploaded PDF files.

2. **Text Chunking**
   - Splits document into manageable chunks.

3. **Vector Memory (FAISS)**
   - Stores embeddings for semantic retrieval.

4. **RAG QA Agent**
   - Retrieves relevant chunks and generates answers using LLM.

5. **FastAPI Backend**
   - Handles PDF upload and question-answering APIs.

6. **Web UI (HTML + CSS + JS)**
   - Chat interface with typing effect and theme support.



##  Architecture Diagram

┌────────────────────┐
│ User (Browser) │
│ Chat UI (HTML/JS) │
└─────────┬──────────┘
│
▼
┌────────────────────┐
│ FastAPI Backend │
│ (API Controller) │
└─────────┬──────────┘
│
├── PDF Upload
│
▼
┌────────────────────┐
│ PDF Reader │
│ (PyPDF) │
└─────────┬──────────┘
│
▼
┌────────────────────┐
│ Text Chunking │
│ (Preprocessing) │
└─────────┬──────────┘
│
▼
┌────────────────────┐
│ Vector Store │
│ (FAISS Embeddings) │
└─────────┬──────────┘
│
│ User Question
▼
┌────────────────────┐
│ RAG QA Agent │
│ (Context Retrieval)│
└─────────┬──────────┘
│
▼
┌────────────────────┐
│ Local LLM │
│ (Ollama) │
└─────────┬──────────┘
│
▼
┌────────────────────┐
│ Answer + Confidence│
│ (Typed Response) │
└────────────────────┘


##  Tech Stack

- **Backend:** FastAPI
- **LLM:** Local LLM via Ollama
- **Vector DB:** FAISS
- **Framework:** LangChain
- **Frontend:** HTML, CSS, JavaScript
- **PDF Processing:** PyPDF
- **UI Features:** Light/Dark Mode, Typing Effect

##  Use Cases

- Resume Analysis
- Academic Notes Q&A
- Research Paper Understanding
- Document Intelligence Systems

## Key Learnings

- Designed Agentic AI systems with planning and memory
- Implemented Retrieval-Augmented Generation (RAG)
- Built full-stack AI applications
- Improved UX with ChatGPT-like interactions

##  How to Run Locally

### 1. Clone the repository
```bash
git clone https://github.com/your-username/agentic-ai-pdf-chat.git
cd agentic-ai-pdf-chat

2. Create virtual environment
python -m venv venv
source venv\Scripts\activate

3. Install dependencies
pip install -r requirements.txt

4. Start Ollama and pull model
ollama pull llama3

5. Run the app
uvicorn app:app --reload

👨‍💻 Author
Anshul Sharma AI/ML Student | Developer

⭐ Show Your Support
If you like this project, give it a ⭐ on GitHub!

Anshul sharma B.Tech (AI & ML) Student


Open browser:

http://127.0.0.1:8000/
