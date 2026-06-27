# AI Knowledge Assistant

A local Retrieval-Augmented Generation (RAG) based AI assistant that allows users to interact with their own documents using natural language.

The system retrieves relevant information from uploaded documents and generates accurate answers using a locally running Large Language Model (LLM).

The project uses **Ollama + Qwen 2.5 3B** for local AI generation, ensuring privacy because documents and conversations remain on the user's machine.

---

# Features

* Upload and process PDF documents
* Semantic document search using vector embeddings
* Retrieval-Augmented Generation (RAG) pipeline
* Conversational AI interface
* Fully local LLM inference using Ollama
* Source citation with document name and page number
* FAISS vector database for fast similarity search

---

# System Architecture

Workflow:

```
User Question
      |
      ↓
Streamlit Interface
      |
      ↓
Query Processing
      |
      ↓
FAISS Vector Database
      |
      ↓
Relevant Document Retrieval
      |
      ↓
Qwen 2.5 3B (Ollama)
      |
      ↓
Generated Answer
```

---

# Technologies Used

## Programming Language

* Python 3.12

## Frontend

* Streamlit

## LLM

* Ollama
* Qwen 2.5 3B

## RAG Framework

* LangChain

## Embeddings

* Sentence Transformers
* all-MiniLM-L6-v2

## Vector Database

* FAISS

## Document Processing

* PyPDF

---

#  Project Structure

```
AI-Knowledge-Assistant/

│
├── app.py
├── run.bat
├── requirements.txt
├── README.md
│
├── src/
│   ├── document_loader.py
│   ├── text_splitter.py
│   ├── embeddings.py
│   ├── vector_database.py
│   └── rag_pipeline.py
│
├── screenshots/
│   └── application screenshots
├── architecture diagram
│
├── data/
│   └── documents/
│
└── vectorstore/
    └── FAISS database
```

---

# Installation Guide

## 1. Clone Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_LINK
```

Move into project directory:

```bash
cd AI-Knowledge-Assistant
```

---

## 2. Create Virtual Environment

```bash
python -m venv venv
```

Activate:

Windows PowerShell:

```powershell
venv\Scripts\activate
```

---

## 3. Install Dependencies

```bash
pip install -r requirements.txt
```

---

# Add Documents

Place your PDF files inside:

```
data/documents/
```

Example:

```
data/documents/sample.pdf
```

---

# Create Vector Database

Run:

```bash
python src/vector_database.py
```

This creates the FAISS index used for document retrieval.

---

# Setup Local LLM

Install Ollama:

https://ollama.com

Download Qwen 2.5 3B:

```bash
ollama pull qwen2.5:3b
```

Test:

```bash
ollama run qwen2.5:3b
```

---

# Run Application

Simply execute:

```
run.bat
```

or manually:

```bash
streamlit run app.py
```

The application will open in your browser.

---

# How It Works

1. User asks a question.
2. The query is converted into embeddings.
3. FAISS searches for relevant document chunks.
4. Retrieved context is passed to Qwen 2.5 3B.
5. The LLM generates an answer based on retrieved information.
6. Sources are displayed to the user.

---

# Privacy

This project runs completely locally.

No documents or queries are sent to external AI APIs.

The system uses:

* Local embeddings
* Local vector database
* Local LLM inference

---

# Future Improvements

* Support for DOCX and TXT files
* Better conversation memory
* Multi-user support
* Docker deployment
* Cloud deployment option
* Larger local models
* Improved retrieval ranking

---

# Author

Abdul Wahab Munir

