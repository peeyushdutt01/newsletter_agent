# Newsletter Agent

A small project that generates researched markdown newsletters and exports them to PDF.

## What this repo contains
- `agent.py` — core agent wrapper
- `tools.py` — helper tools (web search, markdown->PDF)
- `app.py` — Streamlit UI to run the agent interactively
- `main.py` — tiny entrypoint

## Prerequisites
- Python 3.11+
- System utilities:
  - Pandoc (for some markdown conversions)
  - A LaTeX distribution (e.g., TeX Live) if you need advanced PDF generation
- An Ollama model or remote LLM configured via `OLLAMA_MODEL` env var (optional)
- A Tavily API key configured via `TAVILY_API_KEY` in a `.env` file

## Installation
Create a virtual environment and install Python deps:

```bash
python -m venv .venv
.venv\Scripts\activate   # Windows
pip install -r requirements.txt
```

> Note: `pandoc` and a LaTeX distribution are system packages and are NOT installed via `pip`.

## Configuration
Create a `.env` file in the project root with at least:

```
TAVILY_API_KEY=your_tavily_api_key_here
OLLAMA_MODEL=ollama:ollama_model_name
MODEL_NAME=ollama_model_name
```

Adjust `OLLAMA_MODEL` to the model string you use (or the remote model configuration).

## Running
- Web UI (Streamlit):

```bash
streamlit run app.py
```

- CLI agent (quick test):

```bash
python agent.py
```

## Notes and troubleshooting
- If you get errors related to `pandoc`/`pdflatex`, install Pandoc and a TeX distribution on your system.
- Verify your `.env` keys are set and not committed to git. `.gitignore` already ignores `.env`.

## Contributing
Add issues or pull requests — include runtime logs and Python version when reporting bugs.
