from config.settings import PROMPTS_DIR
from agents.base_agent import BaseAgent
from models.dialogue import DialogueLine

class ExpertAgent(BaseAgent):

    def __init__(self):

        super().__init__(
            PROMPTS_DIR / "expert_prompt.txt"
        )

    def explain(self, news):

        task = f"""
Explica esta noticia de forma sencilla.

Título:
{news.title}

Resumen:
{news.summary}

Fuente:
{news.source}
"""

        return DialogueLine(
            speaker="Expert",
            emotion="neutral",
            text=self.ask(task)
        )