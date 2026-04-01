from typing import Any, Dict

import requests

from typing_assist.config import AppConfig
from typing_assist.interfaces import LLMService


class OllamaLLMService(LLMService):
    """LLM service that uses a local Ollama server."""

    def __init__(self, config: AppConfig) -> None:
        self._config = config

    def _generate(self, prompt: str, max_tokens: int) -> str:
        url = f"{self._config.ollama_base_url}/api/generate"
        payload: Dict[str, Any] = {
            "model": self._config.ollama_model,
            "prompt": prompt,
            "stream": False,
            "options": {
                "temperature": self._config.temperature,
                "num_predict": max_tokens,
            },
        }

        try:
            response = requests.post(url, json=payload, timeout=120)
            response.raise_for_status()
        except requests.RequestException as exc:
            raise RuntimeError(
                "Failed to call Ollama. Ensure Ollama is running and the model is available."
            ) from exc

        data = response.json()
        text = data.get("response", "").strip()
        if not text:
            raise RuntimeError("LLM returned an empty response.")

        return text

    def summarize(self, text: str, source_lang: str) -> str:
        output_language = "English" if source_lang == "en" else "Spanish"
        prompt = (
            "You are a concise assistant. Create a brief, faithful summary of the user's text.\n"
            f"Write the summary in {output_language}.\n"
            "Use 3-5 sentences max and avoid adding information not present in the text.\n\n"
            "Text:\n"
            f"{text}\n\n"
            "Summary:"
        )
        return self._generate(prompt, self._config.summary_max_tokens)

    def answer_question(
        self,
        english_context: str,
        question: str,
        question_lang: str,
    ) -> str:
        answer_language = "English" if question_lang == "en" else "Spanish"
        prompt = (
            "You answer questions using ONLY the provided context.\n"
            "If the answer is not in context, say you do not know based on the text.\n"
            f"Respond in {answer_language}.\n\n"
            "Context (English):\n"
            f"{english_context}\n\n"
            "Question:\n"
            f"{question}\n\n"
            "Answer:"
        )
        return self._generate(prompt, self._config.answer_max_tokens)
