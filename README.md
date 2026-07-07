# 🛡️ cyb-rag — Personal Cybersecurity Knowledge Base

A **RAG (Retrieval-Augmented Generation)** chatbot that answers cybersecurity
questions using *your own study notes* as the source of truth. Instead of
relying on the LLM's general knowledge, every answer is grounded in the
documents you provide — and the app shows you which file each answer came from.

Built with **LlamaIndex**, **ChromaDB**, local **HuggingFace** embeddings, the
**Groq** LLM API, and a **Streamlit** chat interface.

---

## How it works

```
        ┌─────────────┐   ingest.py    ┌──────────────┐
 docs/  │  your notes │ ─────────────► │  ChromaDB     │
 (.txt, │  + PDFs     │  (one-time)    │  vector store │
 .pdf)  └─────────────┘                │  ./storage/   │
                                       └──────┬───────┘
                                              │ rag_engine.py
                          you ask a question  │ (retrieve top 3)
                                              ▼
                        ┌──────────────────────────────────┐
            app.py  ───►│ Groq LLM (llama-3.3-70b) writes   │
          (Streamlit)   │ an answer from retrieved chunks   │
                        └──────────────────────────────────┘
```

There are two phases:

1. **Ingestion** (`ingest.py`, run once) — reads everything in `docs/`, splits
   it into chunks, embeds each chunk with a local HuggingFace model, and stores
   the vectors in a persistent ChromaDB at `./storage/`.
2. **Querying** (`app.py` + `rag_engine.py`) — for each question, retrieves the
   3 most relevant chunks from your notes and asks the Groq LLM to compose an
   answer using only that context.

**Cost note:** embeddings run locally and are free; only the final answer
generation uses the Groq cloud API.

---

## Project structure

| File / folder      | Purpose                                                        |
| ------------------ | -------------------------------------------------------------- |
| `ingest.py`        | One-time script that builds the ChromaDB vector index          |
| `rag_engine.py`    | Connects to the index + Groq LLM and returns a query engine    |
| `app.py`           | Streamlit chat UI with history and source citations            |
| `docs/`            | Your knowledge base (`.txt` notes and OWASP `.pdf` references) |
| `storage/`         | Generated ChromaDB (git-ignored, rebuilt by `ingest.py`)       |
| `.env`             | Holds `GROQ_API_KEY` (git-ignored)                             |
| `requirements.txt` | Python dependencies                                            |

---

## Setup

### 1. Clone and create a virtual environment

```bash
git clone <your-repo-url>
cd cyb-rag
python -m venv venv
# Windows (PowerShell):
venv\Scripts\Activate.ps1
# macOS / Linux:
source venv/bin/activate
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. Add your Groq API key

Create a `.env` file in the project root:

```
GROQ_API_KEY=your_groq_api_key_here
```

Get a free key at <https://console.groq.com>.

### 4. Add your notes

Drop any `.txt` or `.pdf` files into the `docs/` folder.

---

## Usage

### Step 1 — Build the index (run once, or whenever docs change)

```bash
python ingest.py
```

You should see: `✅ Ingested N documents into ChromaDB!`

### Step 2 — Launch the chat app

```bash
streamlit run app.py
```

Open the URL Streamlit prints (usually <http://localhost:8501>) and start
asking questions about your notes.

---

## Configuration

You can tweak these in the source:

- **Embedding model** (`ingest.py` / `rag_engine.py`):
  `BAAI/bge-small-en-v1.5` — small, fast, runs locally.
- **LLM** (`rag_engine.py`): `llama-3.3-70b-versatile` via Groq.
- **Retrieval depth** (`rag_engine.py`): `similarity_top_k=3` — how many chunks
  are retrieved per question.

> ⚠️ The embedding model in `ingest.py` and `rag_engine.py` must always match,
> otherwise retrieval will return poor results.

---

## Tech stack

- [LlamaIndex](https://www.llamaindex.ai/) — RAG orchestration
- [ChromaDB](https://www.trychroma.com/) — local vector store
- [HuggingFace `bge-small-en-v1.5`](https://huggingface.co/BAAI/bge-small-en-v1.5) — local embeddings
- [Groq](https://groq.com/) — fast LLM inference
- [Streamlit](https://streamlit.io/) — web UI
