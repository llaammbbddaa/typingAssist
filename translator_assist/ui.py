import tkinter as tk
from tkinter import messagebox, scrolledtext, ttk

from typing_assist.config import AppConfig
from typing_assist.controller import TypingAssistController
from typing_assist.language_detection import EnglishSpanishDetector
from typing_assist.llm import OllamaLLMService
from typing_assist.translation import HuggingFaceTranslator


class TypingAssistApp:
    def __init__(self) -> None:
        self._root = tk.Tk()
        self._root.title("Typing Assist - EN/ES Local AI")
        self._root.geometry("980x760")

        self._controller = self._build_controller()
        self._build_ui()

    def _build_controller(self) -> TypingAssistController:
        config = AppConfig()
        detector = EnglishSpanishDetector()
        translator = HuggingFaceTranslator(config)
        llm = OllamaLLMService(config)
        return TypingAssistController(detector=detector, translator=translator, llm=llm)

    def _build_ui(self) -> None:
        frame = ttk.Frame(self._root, padding=12)
        frame.pack(fill=tk.BOTH, expand=True)

        ttk.Label(frame, text="Input Text (English or Spanish)").pack(anchor=tk.W)
        self.input_text = scrolledtext.ScrolledText(frame, height=10, wrap=tk.WORD)
        self.input_text.pack(fill=tk.BOTH, expand=False, pady=(4, 8))

        self.process_button = ttk.Button(
            frame,
            text="Translate + Summarize",
            command=self._on_process,
        )
        self.process_button.pack(anchor=tk.W, pady=(0, 12))

        ttk.Label(frame, text="Translation (opposite language)").pack(anchor=tk.W)
        self.translation_output = scrolledtext.ScrolledText(frame, height=8, wrap=tk.WORD)
        self.translation_output.pack(fill=tk.BOTH, expand=False, pady=(4, 8))
        self.translation_output.configure(state=tk.DISABLED)

        ttk.Label(frame, text="Summary").pack(anchor=tk.W)
        self.summary_output = scrolledtext.ScrolledText(frame, height=8, wrap=tk.WORD)
        self.summary_output.pack(fill=tk.BOTH, expand=False, pady=(4, 12))
        self.summary_output.configure(state=tk.DISABLED)

        ttk.Separator(frame, orient=tk.HORIZONTAL).pack(fill=tk.X, pady=8)

        ttk.Label(frame, text="Ask a Question About the Input").pack(anchor=tk.W)
        self.question_input = scrolledtext.ScrolledText(frame, height=4, wrap=tk.WORD)
        self.question_input.pack(fill=tk.BOTH, expand=False, pady=(4, 8))

        self.ask_button = ttk.Button(frame, text="Ask", command=self._on_ask)
        self.ask_button.pack(anchor=tk.W, pady=(0, 8))

        ttk.Label(frame, text="Answer").pack(anchor=tk.W)
        self.answer_output = scrolledtext.ScrolledText(frame, height=8, wrap=tk.WORD)
        self.answer_output.pack(fill=tk.BOTH, expand=True, pady=(4, 0))
        self.answer_output.configure(state=tk.DISABLED)

    def _set_output(self, widget: scrolledtext.ScrolledText, value: str) -> None:
        widget.configure(state=tk.NORMAL)
        widget.delete("1.0", tk.END)
        widget.insert(tk.END, value)
        widget.configure(state=tk.DISABLED)

    def _on_process(self) -> None:
        text = self.input_text.get("1.0", tk.END)
        self.process_button.configure(state=tk.DISABLED)
        self._root.update_idletasks()

        try:
            result = self._controller.process_text(text)
            lang_label = "English" if result.source_language == "en" else "Spanish"
            self._set_output(
                self.translation_output,
                f"Detected input language: {lang_label}\n\n{result.translated_text}",
            )
            self._set_output(self.summary_output, result.summary)
            self._set_output(self.answer_output, "")
        except Exception as exc:  # Basic UI-level error handling.
            messagebox.showerror("Processing Error", str(exc))
        finally:
            self.process_button.configure(state=tk.NORMAL)

    def _on_ask(self) -> None:
        question = self.question_input.get("1.0", tk.END)
        self.ask_button.configure(state=tk.DISABLED)
        self._root.update_idletasks()

        try:
            answer = self._controller.answer_question(question)
            self._set_output(self.answer_output, answer)
        except Exception as exc:  # Basic UI-level error handling.
            messagebox.showerror("Q&A Error", str(exc))
        finally:
            self.ask_button.configure(state=tk.NORMAL)

    def run(self) -> None:
        self._root.mainloop()
