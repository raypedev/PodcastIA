from config.settings import PROMPTS_DIR
from services.llm_service import LLMService


class ScriptAgent:

    def __init__(self):
        self.llm = LLMService()

        self.prompt = (
            PROMPTS_DIR / "script_prompt.txt"
        ).read_text(encoding="utf-8")

    def create_script(self, news):

        text = ""

        for n in news:
            text += f"""
Título:
{n.title}

Resumen:
{n.summary}

Fuente:
{n.source}

-------------------------

"""

        full_prompt = f"""
{self.prompt}

Noticias:

{text}
"""

        return self.llm.ask(full_prompt)