# RAG Day 13: Retrieval with Groq

This example embeds a small set of sample policy statements with Sentence Transformers, retrieves the closest statement for a question using cosine similarity, and asks Groq to answer from that context.

## Setup

1. Install Python 3.11 or newer and [uv](https://docs.astral.sh/uv/).
2. Copy `.env.example` to `.env` and add your `GROQ_API_KEY` to `.env`.
3. From this folder, run `uv sync`.
4. Run `uv run python full_rag.py`.

The first run downloads the `all-MiniLM-L6-v2` model. Keep your real `.env` private; it is ignored by the repository.
