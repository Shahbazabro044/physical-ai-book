# Physical AI Platform - Backend

RAG-powered chatbot API for the Physical AI & Humanoid Robotics educational platform.

## Tech Stack

- **FastAPI** - Modern Python web framework
- **LlamaIndex** - RAG framework for document retrieval
- **Qdrant** - Vector database for embeddings
- **OpenAI** - GPT-4-turbo for chat, text-embedding-3-small for embeddings

## Quick Start

### 1. Install Dependencies

```bash
cd backend
pip install -r requirements.txt
```

### 2. Configure Environment

```bash
cp .env.example .env
# Edit .env and add your OPENAI_API_KEY
```

### 3. Start Qdrant (Optional - uses in-memory fallback if unavailable)

```bash
docker run -p 6333:6333 qdrant/qdrant
```

### 4. Run the Server

```bash
python run.py
```

The API will be available at `http://localhost:8000`

## API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/` | Health check |
| POST | `/api/v1/chat/message` | Send message to chatbot |
| GET | `/api/v1/chat/history/{session_id}` | Get chat history |
| POST | `/api/v1/chat/session` | Create new chat session |
| GET | `/api/v1/chat/status` | Get RAG service status |

## API Documentation

Once running, visit:
- Swagger UI: `http://localhost:8000/docs`
- ReDoc: `http://localhost:8000/redoc`

## Project Structure

```
backend/
├── app/
│   ├── api/           # API route handlers
│   │   └── chat.py    # Chat endpoints
│   ├── core/          # Core modules
│   │   ├── config.py  # Settings and configuration
│   │   └── models.py  # Pydantic models
│   ├── services/      # Business logic
│   │   ├── chat_service.py   # Chat session management
│   │   └── rag_service.py    # LlamaIndex RAG
│   └── main.py        # FastAPI app entry
├── scripts/
│   └── ingest_docs.py # Manual document ingestion
├── requirements.txt
├── run.py             # Dev server runner
└── .env.example
```

## Environment Variables

| Variable | Description | Default |
|----------|-------------|---------|
| `OPENAI_API_KEY` | OpenAI API key (required) | - |
| `QDRANT_URL` | Qdrant server URL | `http://localhost:6333` |
| `QDRANT_API_KEY` | Qdrant API key (optional) | - |
| `QDRANT_COLLECTION_NAME` | Vector collection name | `phusical_ai_docs` |
| `CORS_ORIGINS` | Allowed CORS origins | `http://localhost:3000,http://localhost:5173` |
| `DOCS_PATH` | Path to docs directory | `../docs` |
