# Healthcare RAG AI Assistant

A Retrieval-Augmented Generation (RAG) application that enables users to ask questions about healthcare documents and receive context-aware, source-grounded responses. The system ingests PDF documents, converts them into vector embeddings, stores them in a FAISS vector database, retrieves relevant context using semantic search, and generates accurate answers using a Large Language Model (LLM).

## Project Architecture

PDF Documents → Text Extraction → Chunking → Embeddings → FAISS Vector Store → Retriever → RAG Chain → FastAPI API → User Response

## Tech Stack

* Python
* FastAPI
* LangChain
* OpenAI API
* FAISS Vector Database
* Pydantic
* PyPDF
* Uvicorn
* Environment Variables (.env)

## Features

* PDF document ingestion
* Automated text chunking
* Vector embedding generation
* Semantic similarity search
* FAISS vector database storage
* Retrieval-Augmented Generation (RAG)
* Source-grounded responses
* FastAPI REST API
* Interactive Swagger documentation
* Modular and scalable architecture

## Project Structure

```text
backend/
│
├── app/
│   ├── main.py
│   ├── config.py
│   ├── schemas.py
│   ├── ingestion.py
│   ├── vector_store.py
│   ├── retriever.py
│   ├── rag_chain.py
│   └── chat.py
│
├── data/
│   └── healthcare_policy.pdf
│
├── requirements.txt
├── .env.example
└── .env
```

## API Endpoint

### POST /chat

Request

```json
{
  "question": "What is this document about?"
}
```

Response

```json
{
  "answer": "The document describes healthcare privacy and compliance policies..."
}
```

## How It Works

1. PDF documents are uploaded to the data directory.
2. LangChain extracts and processes document content.
3. Text is split into manageable chunks.
4. OpenAI Embeddings generate vector representations.
5. FAISS stores document embeddings for fast retrieval.
6. User questions are converted into embeddings.
7. Relevant document chunks are retrieved using semantic search.
8. Retrieved context is sent to the LLM.
9. The system generates a grounded answer based on retrieved content.

## Learning Outcomes

Through this project, I gained hands-on experience with:

* Retrieval-Augmented Generation (RAG)
* Vector Databases
* Semantic Search
* OpenAI APIs
* LangChain
* FastAPI Development
* AI Application Architecture
* LLM-powered Question Answering Systems

## Future Improvements

* Multi-document support
* Conversation memory
* User authentication
* Streaming responses
* Docker deployment
* PostgreSQL integration
* Cloud deployment on AWS/Azure
* Evaluation and monitoring framework

```
```
## Run with Docker

Build image:

```bash
docker build -t healthcare-rag-ai-assistant -f backend/Dockerfile .

## Project Overview

This project demonstrates an end-to-end RAG-based AI assistant for healthcare document question answering. It allows users to upload or use healthcare policy PDFs, converts them into chunks, generates embeddings, stores them in a FAISS vector database, retrieves relevant context, and generates source-grounded answers using an LLM.

The goal of this project is to showcase practical AI engineering skills including LLM APIs, RAG, vector search, FastAPI backend development, agent tool calling, evaluation, memory, and Docker deployment.