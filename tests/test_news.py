from services.news_service import NewsService
from services.news_ranker import NewsRanker

service = NewsService()
ranker = NewsRanker()

news = service.get_news(limit_per_source=3)

news = ranker.remove_duplicates(news)

print("\n" + "=" * 60)
print("📰 NOTICIAS ENCONTRADAS")
print("=" * 60)
print(f"\n📰 Noticias después del filtrado: {len(news)}")
for i, item in enumerate(news, start=1):

    print(f"\n{i}. [{item.source}]")
    print(item.title)
    print(item.published)