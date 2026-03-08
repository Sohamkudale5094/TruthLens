# Adaptive Internal Knowledge Assistant

An intelligent document retrieval and question-answering system powered by **LLM** and **RAG (Retrieval-Augmented Generation)**. This application enables users to upload documents, create semantic embeddings, and query information through a conversational AI interface.

## 🎯 Project Overview

The Adaptive Internal Knowledge Assistant is a **FastAPI-based** backend system that leverages:
- **LangGraph** for multi-agent orchestration
- **Vector embeddings** using sentence-transformers for semantic search
- **Groq API** for LLM inference
- **PostgreSQL** with pgvector for efficient similarity search
- **Document processing** for PDFs and text files

The system uses a **multi-agent architecture** with conditional routing to handle user queries intelligently, including greeting detection, document-based QA, and fallback responses.

---

## 📋 Table of Contents

- [Features](#features)
- [Tech Stack](#tech-stack)
- [Project Structure](#project-structure)
- [Installation](#installation)
- [Configuration](#configuration)
- [API Endpoints](#api-endpoints)
- [How It Works](#how-it-works)
- [Database Schema](#database-schema)
- [Contributing](#contributing)

---

## ✨ Features

### Core Capabilities
- **User Management**: Create and manage user sessions with unique IDs
- **Document Upload & Processing**: Support for PDF and text file uploads
- **Smart Chunking**: Configurable text chunking with overlap for better context preservation
- **Semantic Embeddings**: Generate vector embeddings for documents and queries
- **Vector Search**: Fast similarity search using PostgreSQL pgvector
- **Document Summarization**: Auto-generate LLM-based summaries for uploaded documents
- **Multi-Agent QA System**: Intelligent routing between greeting, RAG, and fallback agents
- **Chat History Management**: Track conversation history per user session
- **Adaptive Responses**: Rephrase and contextualize answers based on document content

---

## 🛠 Tech Stack

### Backend
- **Framework**: FastAPI 0.124.4
- **Server**: Uvicorn 0.38.0
- **LLM Orchestration**: LangGraph 1.0.5
- **ORM**: SQLAlchemy 2.0.45
- **Vector Database**: PostgreSQL with pgvector 0.4.2

### AI/ML
- **LLM Provider**: Groq API
- **Embedding Model**: Sentence-Transformers 5.2.0
- **Text Processing**: pypdf 6.4.2

### Database
- **Primary**: PostgreSQL with psycopg2 2.9.11
- **Vector Support**: pgvector extension
- **Migrations**: Alembic 1.17.2

### Utilities
- **Configuration**: python-dotenv 1.2.1
- **Data Validation**: Pydantic 2.12.5 with email support
- **File Handling**: python-multipart 0.0.21

### Python Version
- **Requires**: Python >=3.13, <4.0.0

---

## 📁 Project Structure

```
adaptive_internal_knowledge_assistant/
├── main.py                          # FastAPI application entry point
├── pyproject.toml                   # Poetry dependencies and project config
├── alembic.ini                      # Database migration config
├── README.md                        # This file
│
├── alembic/                         # Database migrations
│   ├── env.py
│   ├── script.py.mako
│   └── versions/                    # Migration files
│       ├── 4099b00f43d8_document_embeddings_table.py
│       ├── af582cdd9f53_users_table.py
│       ├── ba846b49d684_summary_table.py
│       ├── bc6d52f8b2b7_chat_history_table.py
│       └── dc7c20c6bad1_changed_datatype_of_message_column.py
│
├── src/
│   ├── langgraph/
│   │   └── orchestration/
│   │       ├── agents.py            # Multi-agent definitions (supervisor, RAG, greeting, etc.)
│   │       ├── graph_chat.py        # LangGraph state machine and routing logic
│   │       └── state_schema.py      # ChatState TypedDict schema
│   │
│   ├── llm/
│   │   ├── invoke_llm.py            # LLM API calls to Groq
│   │   ├── llm_schemas.py           # Pydantic schemas for LLM responses
│   │   └── prompt.py                # System prompts for different agents
│   │
│   ├── models/
│   │   ├── session.py               # Database session management
│   │   ├── user.py                  # User model
│   │   ├── chat_history.py          # Chat history model
│   │   ├── document_summary.py       # Document summary model with embeddings
│   │   ├── document_embeddings.py    # Text chunk embeddings model
│   │   └── __init__.py
│   │
│   ├── repository/
│   │   ├── user.py                  # User data access layer
│   │   ├── chat.py                  # Chat history data access layer
│   │   ├── document_embedding.py    # Embedding data access layer
│   │   ├── document_summary.py      # Summary data access layer
│   │   └── schemas/                 # Database query schemas
│   │
│   ├── routers/
│   │   ├── user.py                  # User registration endpoint
│   │   ├── chat.py                  # Chat query endpoint
│   │   ├── document_upload.py       # File upload endpoint
│   │   └── __init__.py
│   │
│   ├── services/
│   │   ├── user.py                  # User service logic
│   │   ├── chat.py                  # Chat service logic
│   │   ├── document_upload.py       # File upload service
│   │   ├── document_embedding.py    # Embedding service
│   │   ├── document_summary.py      # Summary service
│   │   ├── semantic_search.py       # Vector similarity search
│   │   ├── create_embedding.py      # Embedding generation
│   │   ├── create_summary.py        # Summary generation
│   │   ├── create_chunks.py         # Text chunking logic
│   │   ├── extract_content.py       # PDF/text extraction
│   │   ├── text_extraction.py       # Text processing utilities
│   │   ├── final_answer.py          # Answer post-processing
│   │   ├── date_parser.py           # Date parsing utilities
│   │   └── __init__.py
│   │
│   ├── utils/
│   │   ├── config.py                # Environment configuration loader
│   │   └── constants/
│   │       ├── file_types.py        # Supported file types
│   │       └── response.py          # Response constants
│   │
│   └── __init__.py
│
├── tests/                           # Test files
│   └── __init__.py
│
├── uploads/                         # Uploaded documents storage
│   ├── Engineering_guidelines_v1.txt
│   ├── Engineering_guidelines_v2.txt
│   └── Incident Response Runbook.txt
│
└── __pycache__/                     # Python cache files

```

---

## 🚀 Installation

### Prerequisites
- Python 3.13+
- PostgreSQL 12+ with pgvector extension
- pip or Poetry package manager

### Step 1: Clone the Repository
```bash
git clone <repository-url>
cd adaptive_internal_knowledge_assistant
```

### Step 2: Create Virtual Environment
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

### Step 3: Install Dependencies
Using Poetry:
```bash
poetry install
```

Or using pip:
```bash
pip install -r requirements.txt
```

### Step 4: Set Up PostgreSQL Database
```bash
# Create database
createdb adaptive_knowledge_db

# Enable pgvector extension
psql -d adaptive_knowledge_db -c "CREATE EXTENSION IF NOT EXISTS vector;"
```

### Step 5: Run Database Migrations
```bash
alembic upgrade head
```

### Step 6: Create `.env` File
```env
# Database Configuration
DB_HOST=localhost
DB_PORT=5432
DB_USER=postgres
DB_PASS=your_password
DB_NAME=adaptive_knowledge_db

# LLM Configuration
LLM_API_KEY=your_groq_api_key
OUTPUT_PARSER_MODEL=mixtral-8x7b-32768
EMBEDDING_MODEL=all-MiniLM-L6-v2

# Text Processing
CHUNKING_SIZE=500
CHUNKING_OVERLAP=50

# Security
SECRET_KEY=your_secret_key
ALGORITHM=HS256
```

### Step 7: Run the Application
```bash
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

The API will be available at: `http://localhost:8000`

---

## ⚙️ Configuration

All configuration is managed through environment variables in the `.env` file:

| Variable | Description | Example |
|----------|-------------|---------|
| `DB_HOST` | PostgreSQL server host | `localhost` |
| `DB_PORT` | PostgreSQL server port | `5432` |
| `DB_USER` | Database username | `postgres` |
| `DB_PASS` | Database password | `password` |
| `DB_NAME` | Database name | `adaptive_knowledge_db` |
| `LLM_API_KEY` | Groq API key | `gsk_xxxxx` |
| `OUTPUT_PARSER_MODEL` | LLM model for parsing | `mixtral-8x7b-32768` |
| `EMBEDDING_MODEL` | Sentence-transformer model | `all-MiniLM-L6-v2` |
| `CHUNKING_SIZE` | Text chunk size (words) | `500` |
| `CHUNKING_OVERLAP` | Overlap between chunks | `50` |
| `SECRET_KEY` | JWT secret key | `your_secret_key` |
| `ALGORITHM` | Encryption algorithm | `HS256` |

---

## 🔌 API Endpoints

### 1. **User Registration**
```http
POST /get_user_id
Content-Type: application/json

{
  "username": "user@example.com"
}
```
**Response:**
```json
{
  "chat_id": "550e8400-e29b-41d4-a716-446655440000",
  "username": "user@example.com"
}
```

### 2. **Upload Document**
```http
POST /uploadfile/
Content-Type: multipart/form-data

file: <document.pdf or document.txt>
```
**Response:**
```json
{
  "msg": "Successfully stored document.pdf",
  "Summary": "Document summary generated by LLM..."
}
```

### 3. **Chat Query**
```http
POST /chat_by_id
Content-Type: application/json

{
  "chat_id": "550e8400-e29b-41d4-a716-446655440000",
  "message": "What are the engineering guidelines?"
}
```
**Response:**
```json
{
  "chat_id": "550e8400-e29b-41d4-a716-446655440000",
  "question": "What are the engineering guidelines?",
  "answer": "Based on the uploaded documents, the engineering guidelines include..."
}
```

---

## 🧠 How It Works

### Document Upload Flow
1. User uploads a PDF or text file
2. Text is extracted from the document
3. Text is split into chunks (configurable size and overlap)
4. LLM generates a summary of the document
5. Chunks are converted to vector embeddings using sentence-transformers
6. Summary and chunk embeddings are stored in PostgreSQL with pgvector
7. Document metadata is saved for future reference

### Query Processing Flow

```
User Question
    ↓
[Supervisor Agent] → Route to appropriate agent
    ↓
    ├─→ [Greeting Agent] → If detected as greeting → Generate greeting response
    │
    └─→ [Question Rephrase Agent] → Rephrase for clarity
            ↓
        [Semantic Search] → Find relevant documents & chunks
            ↓
        [Answer Generation Agent] → Generate answer with context
            ↓
        [Fallback Agent] → If no relevant docs found
    ↓
[Final Answer] → Return response to user
```

### Multi-Agent Architecture

1. **Supervisor Agent**: Routes incoming queries to appropriate handlers
2. **Greeting Agent**: Detects and responds to greetings
3. **Question Rephrase Agent**: Reformulates questions for better retrieval
4. **Answer Generation Agent**: Generates answers using retrieved context
5. **Fallback Agent**: Handles queries with insufficient relevant documents

### Vector Search
- Query is embedded using the same model as document chunks
- Similarity search is performed using pgvector cosine distance
- Top-3 most similar documents are retrieved (similarity > 0.40)
- Top-4 most similar chunks from those documents are retrieved (similarity > 0.50)

---

## 📊 Database Schema

### user_ids Table
```sql
CREATE TABLE user_ids (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  username VARCHAR NOT NULL
);
```

### chat_history Table
```sql
CREATE TABLE chat_history (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  chat_id UUID NOT NULL,
  role VARCHAR NOT NULL,
  message VARCHAR NOT NULL,
  created_at TIMESTAMP DEFAULT now(),
  deleted_at TIMESTAMP,
  created_by UUID,
  deleted_by UUID
);
```

### document_summary Table
```sql
CREATE TABLE document_summary (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  document_name VARCHAR NOT NULL,
  summary VARCHAR NOT NULL,
  embeddings_stored vector(384),
  uploaded_at TIMESTAMP DEFAULT now()
);
```

### document_embeddings Table
```sql
CREATE TABLE document_embeddings (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  document_id UUID NOT NULL,
  document_name VARCHAR NOT NULL,
  chunks VARCHAR NOT NULL,
  text_embeddings vector(384),
  uploaded_at TIMESTAMP DEFAULT now()
);
```

---

## 🔄 Workflow Example

### Step 1: User Registration
```bash
curl -X POST "http://localhost:8000/get_user_id" \
  -H "Content-Type: application/json" \
  -d '{"username":"john@example.com"}'
```

### Step 2: Upload Document
```bash
curl -X POST "http://localhost:8000/uploadfile/" \
  -F "file=@Engineering_guidelines.pdf"
```

### Step 3: Ask Question
```bash
curl -X POST "http://localhost:8000/chat_by_id" \
  -H "Content-Type: application/json" \
  -d '{
    "chat_id":"550e8400-e29b-41d4-a716-446655440000",
    "message":"What are the key engineering guidelines?"
  }'
```

---

## 📝 Environment Example

See `.env.example` for a complete template:
```env
DB_HOST=localhost
DB_PORT=5432
DB_USER=postgres
DB_PASS=password
DB_NAME=adaptive_knowledge_db
LLM_API_KEY=gsk_xxxxxxxxxxxxxx
OUTPUT_PARSER_MODEL=mixtral-8x7b-32768
EMBEDDING_MODEL=all-MiniLM-L6-v2
CHUNKING_SIZE=500
CHUNKING_OVERLAP=50
SECRET_KEY=your_secret_key_here
ALGORITHM=HS256
```

---

## 🤝 Contributing

1. Create a feature branch: `git checkout -b feature/your-feature`
2. Commit changes: `git commit -m "Add your feature"`
3. Push to branch: `git push origin feature/your-feature`
4. Submit a pull request

---

## 📄 License

This project is proprietary and developed by Coditas.

---

## 📧 Contact

For questions or support, contact: [soham.kudale@coditas.com](mailto:soham.kudale@coditas.com)

---

## 🗺️ Roadmap

- [ ] Add user authentication with JWT
- [ ] Implement role-based access control
- [ ] Support for more document formats (Excel, Word, etc.)
- [ ] Fine-tuning capabilities for custom LLM models
- [ ] Real-time collaboration features
- [ ] Advanced analytics and usage tracking
- [ ] Multi-language support

---

**Last Updated**: March 8, 2026
