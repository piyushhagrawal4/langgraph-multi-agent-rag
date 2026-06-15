# Simple Multi-Agent RAG using LangGraph

A beginner-friendly Retrieval-Augmented Generation (RAG) application built with:

- LangGraph
- LangChain
- ChromaDB
- HuggingFace Embeddings
- Groq (Llama 3.3)

## Architecture

User Question
→ Retriever Agent
→ Research Agent
→ Writer Agent
→ Final Answer

## Setup

```bash
pip install -r requirements.txt
```

Create a `.env`:

```env
GROQ_API_KEY=your_key_here
```

Run ingestion:

```bash
python ingest.py
```

Run application:

```bash
python main.py
```
