# Typing Assist (Local EN/ES Translation + Summary + Q&A)

A fully local desktop app using Tkinter that:
- detects whether input is English or Spanish,
- translates into the opposite language,
- summarizes the input with a self-hosted LLM,
- answers follow-up questions using the English version of the content as context.

## Tech Stack
- UI: Tkinter
- Language detection: `langdetect`
- Translation (local): Hugging Face Transformers with OPUS-MT models
  - `Helsinki-NLP/opus-mt-en-es`
  - `Helsinki-NLP/opus-mt-es-en`
- LLM (local): Ollama HTTP API

## Project Structure

- `app.py`: entry point
- `typing_assist/config.py`: backend configuration
- `typing_assist/interfaces.py`: service contracts
- `typing_assist/language_detection.py`: English/Spanish detection
- `typing_assist/translation.py`: local translation service
- `typing_assist/llm.py`: Ollama summarization + Q&A
- `typing_assist/controller.py`: orchestration and English-context policy for Q&A
- `typing_assist/ui.py`: Tkinter interface

## Prerequisites

1. Python 3.10+ installed.
2. Ollama installed locally and running.
3. Pull an Ollama model (default in config is `llama3.1:8b`):

```bash
ollama pull llama3.1:8b
```

## Setup

```bash
python -m venv .venv
source .venv/bin/activate
pip install --upgrade pip
pip install -r requirements.txt
```

Notes:
- First translation run downloads the OPUS-MT models to local cache.
- `torch` install may vary by system (CPU/GPU). If needed, install torch from the official selector first, then run `pip install -r requirements.txt` again.

## Run

```bash
python app.py
```

## How Q&A Context Works

- If input is English: Q&A context = original English input.
- If input is Spanish: app translates to English first, then uses that English translation as Q&A context.

This behavior is implemented in `TypingAssistController`.

## Backend Swapping

The app uses interfaces in `typing_assist/interfaces.py`, so you can replace:
- translator backend (e.g., NLLB) by implementing `Translator`,
- LLM backend by implementing `LLMService`.
