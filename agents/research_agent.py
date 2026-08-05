from datetime import datetime

from agents.base_agent import BaseAgent
from models.research_result import ResearchResult
from services.research_storage import ResearchStorage


class ResearchAgent(BaseAgent):

    def __init__(self):

        super().__init__("research_prompt.txt")

        self.storage = ResearchStorage()

    def research(self, topic: str):

        if self.storage.exists(topic):
            print("\n📁 Investigación encontrada en memoria.\n")
            answer = self.storage.load(topic)

        else:
            print("\n🧠 Investigando con la IA...\n")

            answer = self.ask(f"""
Tema:

{topic}
""")

            self.storage.save(topic, answer)

            print("\n💾 Investigación guardada.\n")

        return ResearchResult(
            topic=topic,
            summary=answer,
            created_at=datetime.now()
        )