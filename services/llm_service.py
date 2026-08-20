import ollama

from config.settings import MODEL


class LLMService:

    def ask(self, prompt: str, system: str | None = None):

        messages = []

        if system:
            messages.append(
                {
                    "role": "system",
                    "content": system
                }
            )

        messages.append(
            {
                "role": "user",
                "content": prompt
            }
        )

        response = ollama.chat(
            model=MODEL,
            messages=messages
        )

        return response["message"]["content"]