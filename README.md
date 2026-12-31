# AI Engineering — Learning Log

Hands-on notes, experiments, and scripts from learning AI engineering with a
backend-first focus.


## Progress

| Week | Topics | Code | Notes |
|---|---|---|---|
| 1 | LLM API basics, system prompts & temperature, tokens, structured output (Pydantic + JSON mode) | Done | Done |
| 2 | Prompt engineering, ReAct chain, prompt chaining, streaming | Done | Partial (days 1–3 pending) |
| 3 | RAG intro, embeddings, full RAG pipeline, Qdrant vector DB | Done | Partial (days 1–3 pending) |

### Week 1 — LLM API mechanics

- **Day 1** — First LLM call with the Groq SDK, env handling with `python-dotenv`, usage & token counts (`hello_llm.py`)
- **Day 2** — System role and temperature (`sys_temp.py`)
- **Day 3** — Tokens and tokenization (`tokens.py`)
- **Day 4** — Pydantic schemas + JSON mode for structured outputs (`json_pydantic.py`)

### Week 2 — Prompting and chains

- **Day 1** — Prompt engineering: role, task, constraints (`prompt_eng.py`)
- **Day 2** — ReAct chain implemented from scratch with regex parsing (`ReAct_chain.py`)
- **Day 3** — Prompt chaining (`PromptChain.py`)
- **Day 4** — Streaming responses (`streaming.py`)

### Week 3 — RAG foundations

- **Day 1** — RAG introduction: small knowledge base + retrieval (`rag_intro.py`)
- **Day 2** — Embeddings with `sentence-transformers` (`embed_rag.py`)
- **Day 3** — Full RAG pipeline: embed → retrieve → generate (`full_rag.py`)
- **Day 4** — Qdrant vector database: collections, upsert, search (`qdrant.py`, `Knowledge.txt`)

## Tech Stack

- Python 3.14
- [uv](https://docs.astral.sh/uv/) for dependency and environment management
- Groq Python SDK
- Pydantic
- `python-dotenv`
- `numpy`, `sentence-transformers`
- `qdrant-client`

## Setup

```bash
uv sync
cp .env.example .env   # fill in your keys
```

`.env`:

```dotenv
GROQ_API_KEY=...
QDRANT_URL=...
QDRANT_API_KEY=...
```

Run any day's script from the repo root:

```bash
uv run python week1/day1/hello_llm.py
```

> `week3/day4/qdrant.py` also needs `QDRANT_URL` and `QDRANT_API_KEY`.



## Author

**Manmoy Mondal**