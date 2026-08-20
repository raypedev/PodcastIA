from config.settings import PROMPTS_DIR
from agents.base_agent import BaseAgent
from models.dialogue import DialogueLine

class SkepticAgent(BaseAgent):

    def __init__(self):

        super().__init__(
            PROMPTS_DIR / "skeptic_prompt.txt"
        )

    def question(self, news):

        task = f"""
Haz una reflexión crítica breve sobre esta noticia.

Título:
{news.title}

Resumen:
{news.summary}

Fuente:
{news.source}

Recuerda:
- Haz una sola intervención.
- Aporta una duda o pregunta interesante.
- No repitas la noticia.
"""

        return DialogueLine(
            speaker="Skeptic",
            emotion="serious",
            text=self.ask(task)
        )