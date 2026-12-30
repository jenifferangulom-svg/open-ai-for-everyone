# Open AI for Everyone
### Community AI Innovation Lab · Guayaquil & Esmeraldas, Ecuador

**Project lead:** Jeniffer Angulo  
**Status:** Early MVP / community technology prototype  
**Language:** Spanish-first interface  
**License:** MIT (see `LICENSE`)

## Overview

Open AI for Everyone is an open-source initiative exploring how open-weight artificial intelligence can become more understandable and useful for families, young people, educators, and small entrepreneurs in Guayaquil and Esmeraldas, Ecuador.

This repository contains the first prototype: a simple educational assistant interface connected to a language model running locally through Ollama.

The project combines three workstreams:

1. Open-source AI experimentation and reproducible prototypes.
2. Practical AI use cases for small businesses and independent entrepreneurs.
3. Accessible community learning resources and workshops.

## Current prototype

The MVP currently provides:
- A Spanish-first Streamlit interface.
- Learning and entrepreneurship use-case categories.
- A local Ollama connection (default model: `qwen2.5:3b`).
- A clearly labelled demo mode when Ollama is unavailable.
- Basic safety guidance discouraging the entry of sensitive information.

This is an early prototype, not a production service. It does not currently provide user accounts, persistent chat history, model fine-tuning, or a deployed public endpoint.

## Run locally

Requirements: Python 3.10+ and [Ollama](https://ollama.com/).

1. Download or clone this repository.
2. Create and activate a virtual environment.
3. Install dependencies:

```bash
pip install -r requirements.txt
```

4. In a separate terminal, start Ollama and download a model:

```bash
ollama pull qwen2.5:3b
```

5. Run the app:

```bash
streamlit run app.py
```

If Ollama is not running, the interface opens in demo mode. Live model responses require a compatible local Ollama model.

## Research direction

The next research phase will compare selected open-weight models on Spanish-language community and small-business tasks. The evaluation will examine:
- Task relevance and answer usefulness.
- Factual reliability and uncertainty handling.
- Spanish-language clarity.
- Response latency and computational requirements.
- Safety, privacy, and harmful or misleading outputs.

See [`docs/research_plan.md`](docs/research_plan.md) and [`evaluation/evaluation_questions.jsonl`](evaluation/evaluation_questions.jsonl).

## Responsible use

- Do not submit passwords, identity numbers, bank information, health records, or other sensitive personal data.
- Verify legal, financial, medical, and other high-impact information with qualified sources.
- Model outputs can be inaccurate or biased.
- The project will document model names, versions, and their individual licenses. Open weights do not automatically mean unrestricted use.

## Roadmap

- [x] Publish initial project concept and prototype structure.
- [x] Build a basic local chat interface.
- [ ] Test the prototype with a small, consent-based group of volunteer users.
- [ ] Create a documented Spanish-language evaluation set.
- [ ] Benchmark selected open-weight models on GPU infrastructure.
- [ ] Publish benchmark findings and reproducible instructions.
- [ ] Develop community learning materials and workshops.
- [ ] Improve accessibility and add feedback mechanisms.

## Contributions

Contributions, issue reports, documentation improvements, and translations are welcome. Please read [`CONTRIBUTING.md`](CONTRIBUTING.md).

## Contact

Project lead: Jeniffer Angulo  
Location: Guayaquil and Esmeraldas, Ecuador  
Project: Open AI for Everyone
