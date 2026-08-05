from config.settings import PROMPTS_DIR
from services.llm_service import LLMService


class BaseAgent:

    def __init__(self, prompt_file: str):

        self.llm = LLMService()

        self.prompt = (
            PROMPTS_DIR / prompt_file
        ).read_text(encoding="utf-8")

    def ask(self, text: str):

        full_prompt = f"""
{self.prompt}

{text}
"""

        return self.llm.ask(full_prompt)