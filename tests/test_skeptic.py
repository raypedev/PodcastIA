from services.news_service import NewsService
from services.news_ranker import NewsRanker
from agents.skeptic_agent import SkepticAgent


def main():

    news_service = NewsService()
    ranker = NewsRanker()
    skeptic = SkepticAgent()

    news = news_service.get_news(limit_per_source=3)
    news = ranker.remove_duplicates(news)

    result = skeptic.question(news[0])

    print("=" * 60)
    print("SKEPTIC AGENT")
    print("=" * 60)

    print(f"Speaker : {result.speaker}")
    print(f"Emotion: {result.emotion}")
    print()
    print(result.text)


if __name__ == "__main__":
    main()