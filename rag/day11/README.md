# Day 11: RAG with Groq

A small retrieval-augmented question-answering exercise. It retrieves a matching fact from a local example knowledge base and asks Groq to answer using that context.

## Setup

1. Install Python 3.11 or newer and [uv](https://docs.astral.sh/uv/).
2. Copy `.env.example` to `.env` and set your `GROQ_API_KEY` in `.env`.
3. From this folder, run `uv sync` and then `uv run python rag_new.py`.

Keep the real `.env` file private; it is ignored by the repository.
