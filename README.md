<div align="center">

# AI Chat API

**A multi-provider AI chat API with real-time web search, built with FastAPI and LangChain.**

[![Python](https://img.shields.io/badge/Python-3.10+-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://python.org)
[![FastAPI](https://img.shields.io/badge/FastAPI-009688?style=for-the-badge&logo=fastapi&logoColor=white)](https://fastapi.tiangolo.com)
[![LangChain](https://img.shields.io/badge/LangChain-1C3C3C?style=for-the-badge&logo=langchain&logoColor=white)](https://langchain.com)

</div>

<p align="center">
  <picture>
      <source media="(prefers-color-scheme: dark)" srcset="./assets/ai-chat-api-dark.svg" />
      <source media="(prefers-color-scheme: light)" srcset="./assets/ai-chat-api-light.svg" />
      <img alt="ai-chat-api — adaptive editorial SVG plate" src="./assets/ai-chat-api-light.svg" width="100%" />
    </picture>
</p>

---

## Features

- **Multi-Provider Support** — Seamlessly switch between Groq, Ollama (local), and Google Gemini with a single parameter
- **Real-Time Web Search** — Integrated DuckDuckGo search tool for current events and live data
- **Agentic AI** — LangChain-powered agent that autonomously decides when to search the web
- **Fast Inference** — Groq delivers sub-second responses with Llama 4 Scout
- **Local-First Option** — Run fully offline with Ollama models
- **Free Tier Friendly** — Generous free tiers across all supported providers

## Architecture

```
ai-chat-api/
├── app/
│   ├── main.py                # FastAPI app entry point
│   ├── api/
│   │   └── routes.py          # POST /chat endpoint
│   ├── core/
│   │   ├── config.py          # Centralized configuration
│   │   └── logging.py         # Logging setup
│   ├── schemas/
│   │   └── chat.py            # Request/Response models
│   ├── services/
│   │   └── agent_service.py   # Multi-provider agent factory
│   └── tools/
│       └── search_tool.py     # DuckDuckGo web search tool
├── .env.example
├── requirements.txt
└── README.md
```

## Quick Start

### 1. Clone and install

```bash
git clone https://github.com/mahinigam/ai-chat-api.git
cd ai-chat-api
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

### 2. Configure environment

```bash
cp .env.example .env
```

Add your API key(s) to `.env`:

| Provider | Environment Variable | Where to get it |
|----------|---------------------|-----------------|
| **Groq** (default) | `GROQ_API_KEY` | [console.groq.com](https://console.groq.com) |
| Google Gemini | `GOOGLE_API_KEY` | [aistudio.google.com](https://aistudio.google.com/apikey) |
| Ollama | No key needed | [ollama.com](https://ollama.com) (runs locally) |

### 3. Run the server

```bash
uvicorn app.main:app --reload
```

The API will be available at `http://127.0.0.1:8000`.

## API Usage

### POST `/chat`

Send a message and receive an AI-generated response. The agent automatically invokes web search when the query requires up-to-date information.

**Request:**

```bash
curl -X POST http://127.0.0.1:8000/chat \
  -H "Content-Type: application/json" \
  -d '{"message": "What is the latest news today?"}'
```

**Response:**

```json
{
  "response": "Here are today's top stories: ..."
}
```

### Switching models at runtime

Pass `llm_model_name` in the request body to use a different model:

```bash
# Groq (default, cloud)
curl -X POST http://127.0.0.1:8000/chat \
  -H "Content-Type: application/json" \
  -d '{"message": "Hello", "llm_model_name": "meta-llama/llama-4-scout-17b-16e-instruct"}'

# Ollama (local, no API key)
curl -X POST http://127.0.0.1:8000/chat \
  -H "Content-Type: application/json" \
  -d '{"message": "Hello", "llm_model_name": "ollama:llama3.1:8b"}'

# Google Gemini
curl -X POST http://127.0.0.1:8000/chat \
  -H "Content-Type: application/json" \
  -d '{"message": "Hello", "llm_model_name": "gemini:gemini-2.0-flash"}'
```

Use the `provider:model` prefix syntax, or pass a known model name and the provider is auto-detected.

## Supported Models

| Provider | Model ID | Tool Calling |
|----------|----------|:------------:|
| Groq | `meta-llama/llama-4-scout-17b-16e-instruct` | Yes |
| Groq | `llama-3.3-70b-versatile` | Yes |
| Groq | `llama-3.1-8b-instant` | Yes |
| Ollama | `llama3.1:8b` | Yes |
| Gemini | `gemini-2.0-flash` | Yes |

## Tech Stack

- **Framework** — FastAPI + Uvicorn
- **AI Orchestration** — LangChain + LangGraph
- **LLM Providers** — Groq, Ollama, Google Gemini
- **Web Search** — DuckDuckGo
