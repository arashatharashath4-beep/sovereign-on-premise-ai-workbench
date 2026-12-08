# 🛡️ Sovereign On-Premise Agentic AI Workbench

An air-gapped, offline multimodal AI workbench engineered to run local Large Language Models (LLMs), Retrieval-Augmented Generation (RAG), and Vision Analysis on standard CPU hardware (8 GB RAM) with zero external cloud dependencies.

## 🚀 Key Features
- **Offline AI Chat & Code Assistant (`qwen3.5:4b`):** Dual-mode conversational and coding assistant optimized for low-latency CPU execution (`think=False`).
- **Dependency-Free Document RAG (`nomic-embed-text`):** Pure-Python PDF/TXT ingestion, overlapping text chunking (600 chars), and Cosine Similarity vector search without heavy external vector DB overhead.
- **Offline Vision & Diagram Analyzer (`qwen3-vl:4b`):** Local Base64 image pipeline for explaining architecture diagrams, charts, and scanned documents.

## 🏗️ Architecture
- **Frontend:** Streamlit (`app.py`)
- **Backend Engines:** Modular Python (`modules/llm_engine.py`, `modules/rag_engine.py`, `modules/vision_engine.py`)
- **Inference Runtime:** Ollama Local REST API (`http://127.0.0.1:11434`)

## ⚙️ How to Run Locally
1. Install [Ollama](https://ollama.com/) and pull the required local models:
   ```bash
   ollama pull qwen3.5:4b
   ollama pull nomic-embed-text
   ollama pull qwen3-vl:4b
