# RAG Support Bot

# RAG Q&A Support Bot

A Retrieval-Augmented Generation (RAG) based backend system that crawls a website, indexes its content using embeddings and a vector database, and answers user questions strictly grounded in the crawled data.

This project demonstrates the complete RAG workflow end-to-end: crawling, cleaning, chunking, embeddings, retrieval, answer generation, and REST API exposure.

---

## Architecture Overview

Client  
│  
▼  
FastAPI REST API  
│  
├── POST /crawl → Crawl → Clean → Chunk → Embed → Index  
│  
└── POST /ask   → Retrieve → Generate Answer (RAG)

The system answers only from retrieved context.  
If relevant information is not found, it responds with **"I don't know"**.

---

## Project Structure

rag-support-bot/  
│  
├── crawling/           # Website crawling  
├── extraction/         # HTML cleaning & text extraction  
├── chunking/           # Text chunking with overlap  
├── embeddings/         # Embedding generation  
├── vector_storage/     # Vector database (FAISS)  
├── retrieval/          # Retrieval + answer generation  
├── api/                # FastAPI REST endpoints  
│  
├── requirements.txt  
├── main.py  
└── README.md  

---

## Requirements

- Python 3.10 or higher  
- Internet access  
- OpenAI API key  

---

## Installation

### 1. Create and activate virtual environment (recommended)

    python -m venv venv
    venv\Scripts\activate

### 2. Install dependencies

    pip install -r requirements.txt

### 3. Set OpenAI API key (Windows PowerShell)

    setx OPENAI_API_KEY "your-api-key-here"

Restart the terminal after setting the key.

Verify the key:

    python -c "import os; print(os.getenv('OPENAI_API_KEY'))"

---

## Running the Application

Start the FastAPI server:

    python -m uvicorn api.app:app

Server runs at:

    http://127.0.0.1:8000

API documentation:

    http://127.0.0.1:8000/docs

---

## API Usage

### POST /crawl

Crawls a website and builds the vector knowledge base.

Request body example:

    {
      "baseUrl": "https://docs.fastapi.tiangolo.com"
    }

Response example:

    {
      "status": "success",
      "pages": 12,
      "chunks": 84
    }

This endpoint **must** be called before `/ask`.

---

### POST /ask

Ask questions against the crawled website content.

Request body example:

    {
      "question": "What is FastAPI?"
    }

Response example:

    {
      "answer": "FastAPI is a modern, fast web framework for building APIs with Python.",
      "sources": [
        "https://docs.fastapi.tiangolo.com/"
      ]
    }

If the answer is not present in the crawled content, the system returns:

    I don't know

---

## Embeddings and Models

- Embedding Model: all-MiniLM-L6-v2  
- Vector Store: FAISS (in-memory)  
- Language Model: gpt-4o-mini  

---

## Limitations

- Vector database is in-memory and resets on restart  
- No authentication or rate limiting  
- Basic crawler without robots.txt handling  
- Character-based chunking (not token-aware)  
- Single-process deployment  

---

## Future Improvements

- Persistent vector storage (Qdrant, Pinecone, PGVector)  
- Token-based chunking  
- Smarter HTML boilerplate removal  
- Background crawling jobs  
- Streaming responses  
- Authentication and rate limiting  
- Frontend UI  

---

## Summary

This project implements a clean, modular RAG architecture focused on correctness and learning.  
It demonstrates how retrieval-first design prevents hallucinations and produces grounded answers.

This system is intended for experimentation and education, not direct production use.
