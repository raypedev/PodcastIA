from pathlib import Path

from services.llm_service import LLMService


class BaseAgent:

    def __init__(self, prompt_path):

        self.llm = LLMService()

        self.system = Path(prompt_path).read_text(
            encoding="utf-8"
        )

    def ask(self, task: str):

        return self.llm.ask(
            prompt=task,
            system=self.system
        )