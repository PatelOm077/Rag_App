# Northwind Robotics Assistant

A RAG-powered chatbot that answers questions about Northwind Robotics — HR policies, employees, offices, products, compensation, all of it. Built with LangChain, ChromaDB, and Gradio.

The interesting part is the model routing. Instead of always hitting the most expensive model, the app looks at how confident the vector search is and picks a model accordingly:

- **Easy questions** (strong match in the docs) → DeepSeek
- **Medium questions** (decent match) → Claude Sonnet
- **Hard questions** (weak match, needs more reasoning) → GPT

This keeps costs down without sacrificing quality on the questions that actually need it.

---

## How it works

1. Documents from `data/` get loaded and semantically chunked using HuggingFace embeddings (`all-MiniLM-L6-v2`)
2. Chunks go into a ChromaDB vector store
3. When you ask a question, it retrieves the top 3 closest chunks and checks the similarity score
4. Based on that score, it picks the right model and generates an answer using only what's in the retrieved context

The UI shows you which tier was used and what the score was, so you can see the routing in action.

---

## Setup

Clone the repo and install dependencies:

```bash
pip install -r requirements.txt
```

Create a `.env` file in the root with your API keys:

```
HF_TOKEN=your_huggingface_token
OPENAI_API_KEY=your_openai_key
DEEPSEEK_API_KEY=your_deepseek_key
ANTHROPIC_API_KEY=your_anthropic_key
```

Then run it:

```bash
python app.py
```

That'll open a Gradio chat UI in your browser.

---

## Project structure

```
app.py          # Gradio UI
retriever.py    # RAG logic + model routing
vectorstore.py  # ChromaDB setup
chunker.py      # Semantic chunking
loader.py       # Loads docs from data/
config.py       # Env vars, model init, embeddings
data/           # Company docs (HR, employees, offices, etc.)
```

---

## Notes

- The `.env` file is gitignored — don't commit your keys
- ChromaDB persists to `./chroma_db/` locally, also gitignored
- If you swap out the data folder, just clear `chroma_db/` and rerun so it re-indexes
