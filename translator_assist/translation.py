from typing import Dict, Tuple

from transformers import pipeline

from typing_assist.config import AppConfig
from typing_assist.interfaces import Translator


class HuggingFaceTranslator(Translator):
    """Translation service backed by locally hosted Hugging Face models."""

    def __init__(self, config: AppConfig) -> None:
        self._config = config
        self._pipelines: Dict[Tuple[str, str], object] = {}

    def _get_pipeline(self, source_lang: str, target_lang: str):
        key = (source_lang, target_lang)
        if key in self._pipelines:
            return self._pipelines[key]

        model_id = self._resolve_model_id(source_lang, target_lang)
        translator = pipeline("translation", model=model_id)
        self._pipelines[key] = translator
        return translator

    def _resolve_model_id(self, source_lang: str, target_lang: str) -> str:
        if source_lang == "en" and target_lang == "es":
            return self._config.model_en_to_es
        if source_lang == "es" and target_lang == "en":
            return self._config.model_es_to_en
        raise ValueError(f"Unsupported translation pair: {source_lang}->{target_lang}")

    def translate(self, text: str, source_lang: str, target_lang: str) -> str:
        if source_lang == target_lang:
            return text

        translator = self._get_pipeline(source_lang, target_lang)
        result = translator(text)
        if not result:
            raise RuntimeError("Translation model returned no output.")

        translated = result[0].get("translation_text", "").strip()
        if not translated:
            raise RuntimeError("Translation output is empty.")

        return translated
