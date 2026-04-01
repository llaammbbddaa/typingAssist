from langdetect import DetectorFactory, LangDetectException, detect

from typing_assist.interfaces import LanguageDetector

# Make language detection deterministic across runs.
DetectorFactory.seed = 0


class EnglishSpanishDetector(LanguageDetector):
    """Detect whether text is English or Spanish.

    If detection fails or returns another language code, fallback is based on
    simple character-level heuristics and defaults to English.
    """

    def detect(self, text: str) -> str:
        cleaned = text.strip()
        if not cleaned:
            raise ValueError("Input text is empty.")

        try:
            detected = detect(cleaned)
            if detected == "en":
                return "en"
            if detected == "es":
                return "es"
        except LangDetectException:
            pass

        # Lightweight fallback heuristic for ambiguous short text.
        if any(ch in cleaned.lower() for ch in ["ñ", "á", "é", "í", "ó", "ú", "¿", "¡"]):
            return "es"

        return "en"
