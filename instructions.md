Build a self-hosted desktop application in Python that provides bilingual text translation, summarization, and question answering for English and Spanish.

Core behavior:
- The user can enter text in either English or Spanish.
- The app detects which of the two languages the input is in.
- It returns a translation into the opposite language.
- It generates a brief summary of the original input using a self-hosted LLM.
- It allows the user to ask follow-up questions about the input.
- For question answering, the LLM should use the English version of the content as context.
  - If the original input is already English, use it directly.
  - If the original input is Spanish, use the translated English text as the context.

UI requirements:
- Use Tkinter for the graphical interface.
- Keep the UI simple, clean, and easy to use.
- Include:
  - a text input area
  - a translate/summarize action
  - an output area for translation
  - an output area for summary
  - a question input area
  - a button to submit questions
  - a response area for LLM answers

Model requirements:
- Use a self-hosted translation model such as NLLB or OPUS-MT.
- Use a self-hosted LLM for summarization and Q&A.
- Prefer Ollama if it is a good fit, but choose a better self-hosted option if one is clearly more appropriate.

Implementation requirements:
- The app should be fully local and not depend on external APIs.
- Organize the code cleanly and make it modular.
- Include basic error handling.
- Make it easy to swap translation or LLM backends later.
- Add comments where needed so the code is easy to modify.

Output:
- Provide the complete working Python code.
- Include any required setup steps and dependencies.
- Explain how to run the application locally.
