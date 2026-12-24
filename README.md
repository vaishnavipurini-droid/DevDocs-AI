

# DevDocs AI – Developer Documentation & Troubleshooting Assistant

An AI-powered Retrieval-Augmented Generation (RAG) application that helps developers understand technical documentation, explore programming concepts, and troubleshoot technical issues.

DevDocs AI allows users to upload documentation files and ask natural-language questions. It uses semantic search, vector embeddings, and Large Language Models (LLMs) to retrieve relevant information and generate context-aware responses.

## Features

### AI & RAG
- Retrieval-Augmented Generation (RAG)
- LangChain integration
- Groq LLM integration
- Gemini embedding integration
- Semantic search
- Context-aware question answering
- Source attribution

### Document Knowledge Base
- PDF document upload
- DOCX document upload
- TXT file upload
- CSV file upload
- JSON file upload
- Dynamic knowledge base updates
- Multiple document support

### Vector Search
- FAISS vector database
- Document chunking
- Embedding-based retrieval
- Similarity search

### Chat Experience
- Natural-language conversations
- Context-aware responses
- Conversation history
- Source document display
- Copy responses
- Responsive chat interface

## Architecture

```text
             User
               |
               v
       React Frontend
          (Vite)
               |
               v
       FastAPI Backend
               |
       Document Upload
               |
               v
       Document Loader
               |
               v
        Text Chunking
               |
               v
      Gemini Embeddings
               |
               v
        FAISS Vector Store
               |
               v
       Semantic Retrieval
               |
               v
       Retrieved Context
               |
               v
          Groq LLM
               |
               v
       Contextual Answer
               |
               v
          User Interface
```

## Tech Stack

### Frontend
- React
- Vite
- JavaScript
- Tailwind CSS
- Axios
- React Toastify
- React Dropzone

### Backend
- Python
- FastAPI
- LangChain
- PyPDF
- Pandas

### AI & Vector Database
- Retrieval-Augmented Generation (RAG)
- Groq LLM
- Google Gemini Embeddings
- FAISS
- Semantic Search

## Project Structure

```text
DevDocs-AI/
│
├── backend/
│   ├── api/
│   ├── memory/
│   ├── rag/
│   ├── services/
│   └── main.py
│
├── frontend/
│   ├── src/
│   ├── public/
│   └── package.json
│
├── knowledge_base/
│   ├── pdfs/
│   ├── txt/
│   ├── docx/
│   ├── jsons/
│   └── csvs/
│
├── vector_store/
│
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md
```

## Installation and Setup

### 1. Clone the Repository

```bash
git clone <your-github-repository-url>
cd <your-project-folder>
```

### 2. Backend Setup

Create a virtual environment:

```bash
python -m venv venv
```

Activate it on Windows:

```powershell
venv\Scripts\activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Create a `.env` file in the project root:

```env
GROQ_API_KEY=your_groq_api_key
GOOGLE_API_KEY=your_google_api_key
```

Start the backend:

```bash
uvicorn backend.main:app --reload
```

Backend URL:

```text
http://127.0.0.1:8000
```

API Documentation:

```text
http://127.0.0.1:8000/docs
```

### 3. Frontend Setup

Open another terminal:

```bash
cd frontend
npm install
npm run dev
```

Frontend URL:

```text
http