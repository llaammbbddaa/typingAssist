from typing import Protocol


class LanguageDetector(Protocol):
    def detect(self, text: str) -> str:
        """Return detected language code: 'en' or 'es'."""


class Translator(Protocol):
    def translate(self, text: str, source_lang: str, target_lang: str) -> str:
        """Translate text from source_lang to target_lang."""


class LLMService(Protocol):
    def summarize(self, text: str, source_lang: str) -> str:
        """Summarize text in the same language as input."""

    def answer_question(
        self,
        english_context: str,
        question: str,
        question_lang: str,
    ) -> str:
        """Answer question using the provided English context."""
