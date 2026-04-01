from dataclasses import dataclass

from typing_assist.interfaces import LLMService, LanguageDetector, Translator


@dataclass
class ProcessingResult:
    source_language: str
    translated_text: str
    summary: str
    english_context: str


class TypingAssistController:
    """Coordinates detection, translation, summarization, and Q&A flows."""

    def __init__(
        self,
        detector: LanguageDetector,
        translator: Translator,
        llm: LLMService,
    ) -> None:
        self._detector = detector
        self._translator = translator
        self._llm = llm
        self._last_english_context = ""

    def process_text(self, text: str) -> ProcessingResult:
        cleaned = text.strip()
        if not cleaned:
            raise ValueError("Please enter input text.")

        source_lang = self._detector.detect(cleaned)
        target_lang = "es" if source_lang == "en" else "en"

        translated = self._translator.translate(cleaned, source_lang, target_lang)
        summary = self._llm.summarize(cleaned, source_lang)

        english_context = cleaned if source_lang == "en" else translated
        self._last_english_context = english_context

        return ProcessingResult(
            source_language=source_lang,
            translated_text=translated,
            summary=summary,
            english_context=english_context,
        )

    def answer_question(self, question: str) -> str:
        cleaned = question.strip()
        if not cleaned:
            raise ValueError("Please enter a question.")
        if not self._last_english_context:
            raise ValueError("Process input text first before asking questions.")

        question_lang = self._detector.detect(cleaned)
        return self._llm.answer_question(
            english_context=self._last_english_context,
            question=cleaned,
            question_lang=question_lang,
        )
