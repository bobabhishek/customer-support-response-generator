# Customer Support Response Generator

A small, prompt-driven Python project demonstrating prompt engineering for generating professional customer support responses using an LLM (example: Azure OpenAI).

## Overview

This repository focuses on designing reusable, parameterized prompt templates and a minimal CLI entrypoint to generate support replies. It intentionally avoids UI or infrastructure concerns — the emphasis is on prompt design and safety.

## Project Structure

customer-support-response-generator/

- .env Optional environment variables (local secrets)
- main.py CLI entrypoint — collects inputs and generates responses
- prompts.py Prompt templates and helpers
- README.md This file
- **pycache**/ Python cache (ignore)
- .idea/ PyCharm project files (ignore)

## Quickstart

1. Set required environment variables (e.g., your Azure/OpenAI key) in `.env` or your shell.
2. Run the script:

```bash
python main.py
```

## Usage

- `main.py` collects the customer message, issue type, and optional context, then uses the templates in `prompts.py` to build a parameterized prompt and request a completion from the configured LLM.

## Notes

- Focus: prompt engineering, safety, and reusable template design.
- No UI, deployment scripts, or cloud provisioning are included.
- Ignore the `.idea/` and `__pycache__/` folders in version control.

If you'd like, I can add a short example showing sample input/output or a `requirements.txt` with commonly used libs.
