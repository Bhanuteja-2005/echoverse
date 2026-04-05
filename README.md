<div align="center">

# 📖 EchoVerse

### AI-Personalized Storytelling Universe

[![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=flat-square&logo=python)](https://python.org)
[![FastAPI](https://img.shields.io/badge/FastAPI-Latest-009688?style=flat-square&logo=fastapi)](https://fastapi.tiangolo.com)
[![LangChain](https://img.shields.io/badge/LangChain-Latest-1C3C3C?style=flat-square)](https://langchain.com)
[![Streamlit](https://img.shields.io/badge/Streamlit-Latest-FF4B4B?style=flat-square&logo=streamlit)](https://streamlit.io)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow?style=flat-square)](LICENSE)

*A living novel where you are the protagonist — emotionally adaptive, memory-driven, evolving chapter by chapter.*

</div>

---

## Overview

EchoVerse is an AI-powered storytelling platform that generates a continuously evolving personalized novel where the **user becomes the protagonist**. The system adapts narrative tone, pacing, and plot direction based on the user's personality traits, interests, and real-time emotional state.

Each chapter passes through a **multi-agent quality pipeline** (Plot → Dialogue → Critic → Composer) before reaching the reader. Story memory persists across sessions using FAISS vector embeddings for genuine long-term narrative continuity.

---

## Key Features

- **Emotion-Aware Storytelling** — HuggingFace sentiment analysis drives narrative tone and pacing
- **Multi-Agent LLM Pipeline** — Specialized LangChain agents for plot, dialogue, critique, and composition
- **Critic Feedback Loop** — Automated quality gate with up to 3 regeneration cycles
- **Persistent RAG Memory** — FAISS vector store saved to disk; survives server restarts
- **Weekly Auto-Generation** — APScheduler delivers chapters automatically for all users
- **RAGAS-Style Evaluation** — Every chapter scored on mood alignment, coherence, engagement
- **LangSmith Tracing** — All LLM calls traced end-to-end
- **One-Command Run** — `run.bat` / `run.sh` handles everything

---

## Architecture

```
User Input (name · traits · interests · mood)
              │
              ▼
┌─────────────────────────────────────────────────┐
│               FastAPI Backend                    │
│  ① Sentiment Analysis  → HuggingFace            │
│  ② Emotion Mapper      → tone/pacing/theme      │
│  ③ RAG Retrieval       → FAISS (persistent)     │
│  ④ Multi-Agent Pipeline (LangChain → Gemini)    │
│     Plot Agent → Dialogue Agent                 │
│     → Critic Loop (≤3×) → Composer Agent        │
│  ⑤ Choice Agent        → 3 branching paths      │
│  ⑥ RAGAS Evaluator     → quality scores         │
│  ⑦ APScheduler         → weekly auto-generation │
└─────────────────────────────────────────────────┘
              │
              ▼
       Streamlit Frontend
```

---

## Quick Start

**Requires:** Python 3.10+ · Free Gemini API key from [aistudio.google.com](https://aistudio.google.com/app/apikey)

```bash
# 1. Clone
git clone https://github.com/Bhanuteja-2005/echoverse
cd echoverse

# 2. Set your API key
cp .env.example .env
# Open .env and set GEMINI_API_KEY=your_key_here

# 3. Run (one command)
# Windows:
run.bat
# Mac/Linux:
chmod +x run.sh && ./run.sh
```

App opens at **http://localhost:8501** · API docs at **http://localhost:8000/docs**

---

## API

### `POST /generate_chapter`
```json
{
  "name": "Arjun Mehta",
  "traits": ["curious", "introverted", "determined"],
  "interests": ["astronomy", "cryptography"],
  "mood": "I feel restless, like something important is just out of reach."
}
```
Returns: `chapter`, `story`, `choices[]`, `meta` (sentiment, RAGAS scores, critic iterations)

---

## Tech Stack

| Layer | Technology |
|---|---|
| LLM | Google Gemini 1.5 Flash via LangChain |
| Embeddings | SentenceTransformers (all-MiniLM-L6-v2) |
| Vector Store | FAISS (persistent to disk) |
| Sentiment | HuggingFace Transformers |
| Backend | FastAPI + APScheduler |
| Frontend | Streamlit |
| Tracing | LangSmith |
| Deployment | Docker + docker-compose |

---

## Project Structure

```
echoverse/
├── run.bat / run.sh       ← one-command launcher
├── Dockerfile
├── docker-compose.yml
├── app/
│   ├── main.py            ← FastAPI + APScheduler (weekly jobs)
│   ├── generator.py       ← critic feedback loop orchestration
│   ├── memory.py          ← persistent FAISS vector store
│   ├── llm.py             ← LangChain + LangSmith wrapper
│   ├── evaluator.py       ← RAGAS-style quality scoring
│   └── agents/            ← plot / dialogue / critic / composer / choice
└── frontend/
    └── app.py             ← Streamlit UI
```

---

## Author

**G. Bhanu Teja** · B.Tech CSE (AI & ML), Mohan Babu University  
bhanuteja.g2005@gmail.com
