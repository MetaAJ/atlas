# Atlas

> **Autonomous Career Intelligence Platform**

Atlas is an AI-powered career intelligence platform that helps engineers analyze resumes, evaluate job fit, identify skill gaps, and prepare for technical careers through Retrieval-Augmented Generation (RAG) and autonomous AI agents.

---

# 🚀 Vision

The vision of Atlas is to build an AI career companion that enables engineers to understand how well they fit a role, identify missing skills, compare themselves against job requirements, and receive actionable guidance to improve their chances of getting hired.

Rather than relying on career consultants or expensive coaching sessions, Atlas aims to provide personalized career intelligence through AI. Users will be able to upload resumes, analyze job descriptions, receive resume improvement suggestions, generate learning roadmaps, and interact with specialized AI agents that assist throughout the job search process.

---

# 🚧 Current Status

**Under Active Development**

**Current Milestone:** Phase 1 – Resume Intelligence (RAG MVP Complete)

---

# 🛠️ Tech Stack

## Backend
- FastAPI
- Python
- Pydantic

## AI & LLM
- OpenAI GPT-5
- Sentence Transformers (BAAI/bge-small-en-v1.5)
- LangChain Text Splitters

## Vector Database
- ChromaDB

## Frontend *(Planned)*
- Next.js

## Future Infrastructure
- PostgreSQL
- Redis
- LangGraph
- Docker

---

# 🗺️ Roadmap

## ✅ Phase 1 — Resume Intelligence *(Completed MVP)*

- Resume upload API
- PDF parsing using PyMuPDF
- Recursive text chunking
- Vector embedding generation
- ChromaDB vector storage
- Semantic similarity search
- GPT-powered grounded question answering
- Source attribution for retrieved answers

---

## 🚧 Phase 2 — Job Intelligence

- Job description upload
- Resume ↔ Job matching
- ATS compatibility analysis
- Missing skills identification
- Resume optimization suggestions

---

## 🔜 Phase 3 — Autonomous Research

- Company research agent
- Interview preparation agent
- Hiring trend analysis
- Personalized learning recommendations

---

## 🔜 Phase 4 — Career Copilot

- Multi-agent orchestration
- Career planning
- Continuous resume improvement
- Personalized AI career mentor

---

# ✨ Current Features

## Resume Processing

- Upload PDF resumes
- Validate uploaded files
- Reject invalid or empty uploads
- Store resumes using UUID-based filenames
- Preserve original filenames

## Resume Intelligence

- Extract text using **PyMuPDF**
- Chunk resumes using **RecursiveCharacterTextSplitter**
- Generate embeddings using **BAAI/bge-small-en-v1.5**
- Store embeddings and metadata in **ChromaDB**

## Retrieval-Augmented Generation (RAG)

- Semantic similarity search over uploaded resumes
- Retrieve relevant context using vector embeddings
- Generate grounded responses using GPT-5
- Return supporting source chunks with every response

---

# 🏗️ Current Architecture

```text
                Resume Upload
                      │
                      ▼
              Storage Service
                      │
                      ▼
               Parser Service
                      │
                      ▼
             Chunking Service
                      │
                      ▼
            Embedding Service
                      │
                      ▼
                 ChromaDB
                      │
      ─────────────────────────────────
                      │
                User Question
                      │
                      ▼
           Query Embedding Service
                      │
                      ▼
           Semantic Vector Search
                      │
                      ▼
              Retrieved Chunks
                      │
                      ▼
                 GPT-5 (RAG)
                      │
                      ▼
      Grounded Answer + Source Attribution
```

---

# 📂 Project Structure

```text
backend/
│
├── app/
│   ├── api/
│   ├── schemas/
│   ├── services/
│   │   ├── storage_service.py
│   │   ├── parser_service.py
│   │   ├── chunking_service.py
│   │   ├── embedding_service.py
│   │   ├── vector_store_service.py
│   │   ├── retrieval_service.py
│   │   └── llm_service.py
│   │
│   └── main.py
│
├── uploads/
├── chroma_db/
└── requirements.txt
```

---

# 🎯 Project Goals

- Build a production-grade AI application.
- Demonstrate a modern Retrieval-Augmented Generation (RAG) architecture.
- Explore autonomous and multi-agent AI systems.
- Help engineers make informed career decisions through AI.

---

# 🔮 Future Features

- Resume ATS Scoring
- Resume Improvement Suggestions
- Job Description Matching
- Company Intelligence
- Learning Roadmaps
- Interview Preparation
- Career Planning Agent
- Multi-Agent Orchestration
- Memory-enabled AI Career Copilot

---

# 📌 Current Progress

| Module | Status |
|---------|--------|
| Resume Upload | ✅ |
| PDF Parsing | ✅ |
| Chunking | ✅ |
| Embedding Generation | ✅ |
| ChromaDB Integration | ✅ |
| Semantic Retrieval | ✅ |
| GPT-5 Integration | ✅ |
| Source Attribution | ✅ |
| Job Matching | 🚧 |
| ATS Analysis | 🚧 |
| Multi-Agent System | 🔜 |

---

# 🤝 Contributing

Atlas is currently under active development. Contributions, ideas, and feedback are always welcome.

---

# 📄 License

This project is licensed under the MIT License.