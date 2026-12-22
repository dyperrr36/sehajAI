# Day 7: ReAct tool loop

Demonstrates a simple reasoning and action loop with product-price lookup and calculator tools.

## Run

From this folder, run uv sync, set GROQ_API_KEY locally, then run uv run python reAct_chain.py.

This is a learning example. Its calculator uses Python eval on model-produced text, so do not use it with untrusted inputs or in production.