from services.news_service import NewsService
from services.news_ranker import NewsRanker
from agents.script_agent import ScriptAgent


class OrchestratorAgent:

    def __init__(self):

        self.news_service = NewsService()

        self.ranker = NewsRanker()

        self.script = ScriptAgent()

    def generate_podcast(self):

        print("\n📡 Buscando noticias...\n")

        news = self.news_service.get_news(limit_per_source=3)

        news = self.ranker.remove_duplicates(news)

        print(f"\n📰 Noticias seleccionadas: {len(news)}")

        print("\n✍️ Creando guion...\n")

        return self.script.create_script(news)