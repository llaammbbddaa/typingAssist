from dataclasses import dataclass


@dataclass(frozen=True)
class AppConfig:
    """Configuration for model backends and generation defaults."""

    # Translation models (Hugging Face model IDs)
    model_en_to_es: str = "Helsinki-NLP/opus-mt-en-es"
    model_es_to_en: str = "Helsinki-NLP/opus-mt-es-en"

    # Ollama settings
    ollama_base_url: str = "http://localhost:11434"
    ollama_model: str = "llama3.1:8b"

    # LLM generation defaults
    summary_max_tokens: int = 220
    answer_max_tokens: int = 350
    temperature: float = 0.2
