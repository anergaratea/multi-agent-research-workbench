# Multi-Agent Research Workbench

`Multi-Agent Research Workbench` is an offline-friendly portfolio project that demonstrates how a multi-agent workflow can break down a research request into planning, retrieval, synthesis and critique stages.

It is intentionally lightweight and transparent so the orchestration logic can be understood quickly in interviews or portfolio reviews.

## Agents in the workflow

- `Planner`: rewrites the user objective into smaller research questions
- `Researcher`: retrieves relevant notes from a local knowledge base
- `Synthesizer`: combines evidence into a concise answer
- `Critic`: scores groundedness and flags missing coverage

## Why this project is useful

Many portfolio projects show a chatbot. Fewer show orchestration. This repo highlights system thinking:

- agent decomposition
- tool-like retrieval
- memory of previous runs
- traceability of intermediate outputs

## Features

- Interactive Gradio interface
- Visible step-by-step agent trace
- Local knowledge base for reproducible demos
- Session memory that stores previous objectives and outputs
- Simple groundedness scoring

## Quickstart

```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
python app.py
```

## Good demo prompts

- `Compare how RAG evaluation and agent observability support enterprise adoption.`
- `Summarize the value of document AI for back-office operations.`
- `Create a short briefing on why multi-agent systems need traceability.`

## Future upgrades

- Plug a local LLM or Hugging Face Inference model into the agents
- Add web search tools
- Add experiment persistence with SQLite
- Add FastAPI and deployment config

## License

MIT
