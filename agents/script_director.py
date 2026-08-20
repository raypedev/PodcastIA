from agents.host_agent import HostAgent
from agents.expert_agent import ExpertAgent
from agents.humor_agent import HumorAgent
from agents.skeptic_agent import SkepticAgent

from characters.host import HOST
from characters.expert import EXPERT
from characters.skeptic import SKEPTIC
from characters.humor import HUMOR

from models.scene import Scene


class ScriptDirector:

    def __init__(self):

        self.host = HostAgent()
        self.expert = ExpertAgent()
        self.humor = HumorAgent()
        self.skeptic = SkepticAgent()

    def create_episode(self, news):

        episode = []

        # Introducción
        intro = self.host.generate(news)

        episode.append(
            Scene(
                character=HOST,
                text=intro.text,
                background="Estudio futurista",
                animation="Hablando a cámara"
            )
        )

        # Desarrollo
        for item in news:

            expert = self.expert.explain(item)

            episode.append(
                Scene(
                    character=EXPERT,
                    text=expert.text,
                    background="Pantalla holográfica",
                    animation="Explicando"
                )
            )

            skeptic = self.skeptic.question(item)

            episode.append(
                Scene(
                    character=SKEPTIC,
                    text=skeptic.text,
                    background="Mesa de debate",
                    animation="Pensando"
                )
            )

            humor = self.humor.joke(item)

            episode.append(
                Scene(
                    character=HUMOR,
                    text=humor.text,
                    background="Estudio",
                    animation="Bromeando"
                )
            )

        return episode