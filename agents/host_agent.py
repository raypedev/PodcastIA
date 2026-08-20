from config.settings import PROMPTS_DIR
from agents.base_agent import BaseAgent
from models.dialogue import DialogueLine

class HostAgent(BaseAgent):

    def __init__(self):

        super().__init__(
            PROMPTS_DIR / "host_prompt.txt"
        )

    def generate(self, news):

        text = ""

        for item in news:

            text += f"""
Título:
{item.title}

Resumen:
{item.summary}

Fuente:
{item.source}

-------------------------
"""

        task = f"""
Escribe únicamente la introducción de un episodio de Podcast IA.

No expliques las noticias.

No hagas un resumen.

No enumeres titulares.

Solo saluda, crea interés por el episodio y anima a los oyentes a quedarse.

Estas son las noticias que se tratarán:

{text}
"""

        return DialogueLine(
            speaker="Host",
            emotion="excited",
            text=self.ask(task)
        )