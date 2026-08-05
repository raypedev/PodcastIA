from agents.base_agent import BaseAgent


class VerificationAgent(BaseAgent):

    def __init__(self):

        super().__init__("verification_prompt.txt")

    def verify(self, text: str):

        print("\n🔎 Verificando la investigación...\n")

        return self.ask(f"""
Informe a revisar:

{text}
""")