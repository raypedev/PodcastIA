from config.settings import PROMPTS_DIR
from agents.base_agent import BaseAgent
from models.dialogue import DialogueLine

class HumorAgent(BaseAgent):

    def __init__(self):

        super().__init__(
            PROMPTS_DIR / "humor_prompt.txt"
        )

    def joke(self, news):

        task = f"""
Escribe UNA sola frase graciosa.

Habla en primera persona.

Ejemplo:
"Espero que la IA no descubra mis contraseñas porque tendría mucho que explicar."

No escribas diálogos.
No pongas guiones.
No escribas varias frases.

Título:
{news.title}

Resumen:
{news.summary}

Fuente:
{news.source}
"""

        response = self.ask(task)

        return DialogueLine(
            speaker="Humor",
            emotion="funny",
            text=response.replace("—", "").strip()
        )