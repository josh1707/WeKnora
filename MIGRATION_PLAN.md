# Migration Plan from Go to Python

## Overview
This document outlines the steps to fully migrate the WeKnora backend from Go to Python.
Currently, the basic structure, database connection, authentication (login/register), and system info endpoint have been implemented.

## Status
- [x] Basic Project Structure (FastAPI, SQLAlchemy)
- [x] Database Connection (PostgreSQL)
- [x] Authentication (JWT, Login/Register)
- [x] Tenant Model
- [x] System Info Endpoint
- [x] Docker Configuration

## Next Steps

### 1. Database Models Migration
Port the remaining database models from `migrations/versioned/*.sql` to SQLAlchemy models in `app/models/`.
- Knowledge Base
- Knowledge (Document)
- Chunk
- Session
- Message
- Model (LLM Configuration)
- Evaluation
- MCP Service

### 2. Implement Services/Handlers
Port the business logic from `internal/handler/` and `internal/` services to `app/services/` and `app/api/v1/endpoints/`.
- **Knowledge Base Management**: CRUD operations for knowledge bases.
- **Knowledge Management**: Uploading files, parsing (integration with `docreader`), chunking.
- **Chat/Session Management**: Handling chat sessions, history, and context.
- **LLM Integration**: Interacting with LLMs (Ollama, OpenAI, etc.) - this is a core part.
- **RAG Logic**: Vector search, reranking, and generation.
- **Evaluation**: Implementing evaluation metrics.

### 3. Middleware
- Implement logging middleware similar to the Go version.
- Implement error handling middleware.
- Implement tracing (OpenTelemetry/Jaeger) if needed.

### 4. Integration
- Ensure the Python backend interacts correctly with `docreader`, `postgres`, `redis`, `minio`, `neo4j`, etc.
- Update `docker-compose.yml` environment variables mapping if necessary.

### 5. Testing
- Write unit tests for services and endpoints using `pytest`.
- Perform end-to-end testing with the frontend.

## Dependencies
Ensure all necessary dependencies are added to `requirements.txt` as you add features (e.g., `langchain` or `llama-index` might be useful for RAG, though custom implementation is also possible).
