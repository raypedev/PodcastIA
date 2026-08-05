from agents.research_agent import ResearchAgent
from agents.verification_agent import VerificationAgent


class AgentManager:

    def __init__(self):

        self.research_agent = ResearchAgent()
        self.verification_agent = VerificationAgent()

    def research_and_verify(self, topic: str):

        research = self.research_agent.research(topic)

        verification = self.verification_agent.verify(
            research.summary
        )

        return research, verification