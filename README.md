# Document Research Assistant

**An AI-powered document question-answering system built with Retrieval-Augmented Generation (RAG), FastAPI, and PostgreSQL.**

The Document Research Assistant enables users to retrieve information from PDF documents by asking questions in natural language. Rather than relying entirely on an LLM's pretrained knowledge, the application retrieves relevant content from ingested documents and uses that content to provide context-aware responses.

The project demonstrates the integration of AI capabilities into a modular backend application, combining document processing, vector embeddings, semantic retrieval, database management, and API development.

---

## Overview

Working with large collections of documents often involves manually searching through multiple files to locate specific information. This application addresses that challenge by providing a question-answering interface over a collection of PDF documents.

The system processes documents, converts their content into vector embeddings, stores the resulting representations in a PostgreSQL database, and retrieves relevant document sections when a user submits a question.

The retrieved context is then passed to a language model to generate a response.

## Core Features

- **PDF Ingestion:** Loads PDF documents and extracts their textual content.
- **Document Chunking:** Divides extracted text into smaller sections to support efficient retrieval.
- **Embedding Generation:** Converts text chunks into numerical vector representations.
- **Vector Database Integration:** Stores document content and embeddings in PostgreSQL using pgvector.
- **Semantic Search:** Retrieves document sections based on their relevance to a user's question.
- **LLM Integration:** Uses retrieved document context to generate natural-language answers.
- **REST API:** Provides an interface for submitting questions and receiving responses.
- **Database Migrations:** Uses Alembic to manage database schema changes.
- **Modular Architecture:** Separates document processing, retrieval, database operations, and answer generation into dedicated modules.

## System Architecture

The application follows a Retrieval-Augmented Generation (RAG) architecture.

```text
                 PDF DOCUMENTS
                       |
                       v
                Document Loader
                       |
                       v
                 Text Chunking
                       |
                       v
               Embedding Generation
                       |
                       v
              PostgreSQL + pgvector
                       |
                       |
USER QUESTION ---------+
       |
       v
  FastAPI Endpoint
       |
       v
  Question Embedding
       |
       v
  Semantic Retrieval
       |
       v
  Relevant Document Chunks
       |
       v
  LLM Context Processing
       |
       v
  Generated Answer
       |
       v
  API RESPONSE
```

## Technology Stack

| Technology | Application |
|---|---|
| Python | Core application logic |
| FastAPI | REST API development |
| PostgreSQL | Persistent data storage |
| pgvector | Vector storage and similarity search |
| SQLAlchemy | Database interaction and ORM |
| Alembic | Database schema migrations |
| LangChain | Document processing and AI workflow integration |
| Hugging Face | Text embedding generation |
| Pydantic | Data validation and configuration |

## Project Structure

```text
Document-Research-Assistant/
│
├── alembic/
│   ├── versions/
│   ├── env.py
│   └── script.py.mako
│
├── app/
│   ├── ask.py
│   ├── chunker.py
│   ├── config.py
│   ├── database.py
│   ├── document_loader.py
│   ├── embeddings.py
│   ├── llm.py
│   ├── main.py
│   ├── models.py
│   ├── rag.py
│   ├── retriever.py
│   ├── schema.py
│   └── storage.py
│
├── documents/
│   └── PDF source documents
│
├── .env_example
├── .gitignore
├── alembic.ini
├── requirements.txt
└── README.md
```

## Application Workflow

### 1. Document Loading
PDF files are loaded and their text content is extracted for processing.

### 2. Text Chunking
The extracted content is divided into smaller chunks. This makes it easier to retrieve relevant sections without processing entire documents for every question.

### 3. Embedding Generation
Each chunk is converted into a numerical vector representation using an embedding model.

### 4. Vector Storage
The generated embeddings and their corresponding document content are stored in PostgreSQL using pgvector.

### 5. Question Processing
A user submits a question through the FastAPI endpoint.

### 6. Context Retrieval
The system retrieves document chunks that are semantically relevant to the submitted question.

### 7. Answer Generation
The retrieved content is passed to the language model as context to generate a response.

## Installation and Setup

### Prerequisites

- Python 3.11 or a compatible version supported by the project dependencies.
- PostgreSQL.
- PostgreSQL pgvector extension.
- Git.
- Required AI provider credentials.

### 1. Clone the repository

```bash
git clone https://github.com/vikky-data/Document-Research-Assistant.git
```

### 2. Navigate to the project directory

```bash
cd Document-Research-Assistant
```

### 3. Create a virtual environment

```bash
python -m venv venv
```

### 4. Activate the environment

**Windows PowerShell:**

```powershell
.\venv\Scripts\Activate.ps1
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

### 6. Configure environment variables

Create a `.env` file in the project root using `.env_example` as a reference.

Provide the required database connection settings and AI provider credentials.

**Security:** Never commit your `.env` file, API keys, or database passwords to version control.

### 7. Configure PostgreSQL

Create the application database and enable the pgvector extension.

Ensure that the database connection settings match the values configured in your environment.

### 8. Run database migrations

```bash
alembic upgrade head
```

### 9. Start the application

```bash
uvicorn app.main:app --reload
```

The interactive API documentation is available at:

`http://127.0.0.1:8000/docs`

