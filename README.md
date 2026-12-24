# SehajAI

A collection of small Python exercises exploring LLM applications with Groq chat completions.

## Projects

- Day 1: first LLM request with a user prompt.
- Day 2: system messages and temperature.
- Day 3: prompt and completion token usage.
- Day 4: structured JSON extraction with a Pydantic schema.
- Day 6: prompt design for classifying a support request.
- Day 7: a ReAct-style loop with a product lookup and calculator tool.
- Day 8: a multi-step chain that extracts and compares skills.
- Day 9: streamed model output.
- RAG Day 11: retrieval-based answers using a small knowledge base and Groq.
- RAG Day 12: local text embeddings and cosine similarity with Sentence Transformers.
- RAG Day 13: retrieval from sample documents with local embeddings and Groq.

Each day is a separate uv project with its own pyproject.toml and lockfile.

## Run an example

1. Install uv and a Python version accepted by the selected day folder's pyproject.toml.
2. Change into a day folder, such as day1.
3. Run uv sync.
4. Set GROQ_API_KEY in your environment, or create a local .env file in that folder.
5. Run the script, for example: uv run python hello_llm.py.

The script name varies by folder. The .env files are intentionally excluded from this repository; provide your own Groq API key locally. Never commit API keys.
