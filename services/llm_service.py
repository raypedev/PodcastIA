import ollama

from config.settings import MODEL


class LLMService:

    def ask(self, prompt: str):

        response = ollama.chat(
            model=MODEL,
            messages=[
                {
                    "role": "user",
                    "content": prompt
                }
            ]
        )

        return response["message"]["content"]